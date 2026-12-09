import copy
import hashlib
import json
from pathlib import Path

import pytest

from research_harness.gui.app import create_app
from research_harness.gui.control_mcp import READ_ACTIONS
from research_harness.gui.help import HelpLibrary
from research_harness.investigation import InvestigationService
from research_harness.investigation_model_api import _request, run_model_task
from research_harness.research_engine_gateway import _engine_provider_request
from research_harness.skills import get_skill_catalog


ROOT = Path(__file__).parents[1]
SPEC = json.loads((ROOT / "src/research_harness/examples/investigation/synthetic-spec.json").read_text(encoding="utf-8"))


def _spec(document_type):
    spec = copy.deepcopy(SPEC)
    spec["scope"] = {"document_types": [document_type], "sources": ["epo" if document_type == "patent" else "openalex"],
                     "publication_date_from": None, "patent_jurisdictions": ["JP"] if document_type == "patent" else []}
    spec["languages"] = {"conversation": "ja", "search": ["ja"], "reports": ["ja"], "timezone": "Asia/Tokyo"}
    spec["topic"] = "MOF patent review"
    return spec


def _runtime():
    return {"mode": "api", "data_mode": "synthetic", "allow_network": True,
            "model_api": {"provider": "openai_compatible", "profile": "local", "model": "unit-model",
                          "endpoint": "http://127.0.0.1:1234/v1/chat/completions", "max_output_tokens": 128,
                          "timeout_seconds": 5},
            "budget": {"max_tasks": 8, "max_model_calls": 8}}


class _Reply:
    status_code = 200

    def __init__(self, result):
        self.result = result

    def json(self):
        return {"choices": [{"finish_reason": "stop", "message": {"content": json.dumps(self.result)}}],
                "usage": {"prompt_tokens": 5, "completion_tokens": 3}}


def test_all_bundled_skills_and_resources_are_allowlisted_and_readable():
    catalog = get_skill_catalog()
    items = catalog.list()
    assert len(items) == 20
    assert len({item["id"] for item in items}) == 20
    assert all("SKILL.md" in item["resources"] for item in items)
    resources = [catalog.read(item["id"], resource) for item in items for resource in item["resources"]]
    assert len(resources) == 43
    assert all(item["text"].strip() and len(item["sha256"]) == 64 for item in resources)
    with pytest.raises(KeyError):
        catalog.read("../catalog")
    with pytest.raises(KeyError):
        catalog.read(items[0]["id"], "../../pyproject.toml")


def test_patent_skill_is_frozen_in_model_task_prompt_receipt_and_external_task(tmp_path):
    with InvestigationService(tmp_path) as service:
        run_id = service.create_investigation(_spec("patent"), _runtime(), {})["run_id"]
        task = service.get_pending_tasks(run_id)[0]
        selected = task["payload"]["selected_skills"]
        assert [item["id"] for item in selected] == ["patent-search-strategy"]
        text = selected[0]["instructions"]
        assert selected[0]["sha256"] == hashlib.sha256(text.encode()).hexdigest()

        endpoint, _, request = _request(task, _runtime())
        assert endpoint == _runtime()["model_api"]["endpoint"]
        assert text in request["messages"][0]["content"]
        user_task = json.loads(request["messages"][1]["content"])
        assert user_task["payload"]["selected_skills"] == selected

        result = {"search_plan": {"queries": [{"query_id": "q1", "source": "synthetic-patent",
                  "query": "synthetic membrane patent", "input_refs": [], "parent_query_id": None}]}}
        def fake_post(url, **kwargs):
            assert text in kwargs["json"]["messages"][0]["content"]
            return _Reply(result)
        assert run_model_task(service, run_id, task, post=fake_post)["status"] == "accepted"
        receipt = service.db.execute("SELECT context_path FROM model_call_receipts").fetchone()["context_path"]
        saved = json.loads((Path(tmp_path) / receipt).read_text(encoding="utf-8"))
        assert saved["request_body"]["messages"][0]["content"] == request["messages"][0]["content"]
        assert saved["context"]["payload"]["selected_skills"] == selected


def test_each_patent_modeltask_gets_only_role_and_scope_relevant_skills(tmp_path):
    expected = {
        "planning": {"patent-search-strategy"},
        "patent_search": {"patent-search-strategy", "patent-status-history-check"},
        "evidence_analysis": {"patent-publication-reading", "jp-patent-experiment-evidence"},
        "business_judgment": {"mof-ca-patent-judgment"},
        "synthesis": {"patent-landscape-research"},
        "writing": {"jp-patent-japanese-polishing"},
        "verification": {"jp-patent-patentability"},
    }
    with InvestigationService(tmp_path) as service:
        run_id = service.create_investigation(_spec("patent"), _runtime(), {})["run_id"]
        for role in expected:
            if role == "planning":
                continue
            service._task(run_id, role, "review", {"input_refs": []})
        tasks = {task["role"]: task for task in service.get_pending_tasks(run_id)}
        assert set(tasks) == set(expected)
        for role, expected_ids in expected.items():
            selected = {item["id"] for item in tasks[role]["payload"]["selected_skills"]}
            assert selected == expected_ids
            assert all(len(item["sha256"]) == 64 and item["instructions"] for item in tasks[role]["payload"]["selected_skills"])
        frozen = copy.deepcopy(tasks["patent_search"]["payload"]["selected_skills"])
        assert service.get_pending_tasks(run_id)[1]["payload"]["selected_skills"] == frozen
    catalog = get_skill_catalog()
    english = _spec("patent")
    english["languages"]["reports"] = ["en"]
    assert catalog.selected_for_task("writing", english) == []
    unrelated = _spec("patent")
    unrelated["topic"] = "polymer membrane"
    unrelated["research_question"] = "Compare polymer membrane routes."
    assert catalog.selected_for_task("business_judgment", unrelated) == []


def test_literature_only_task_does_not_receive_patent_guidance(tmp_path):
    with InvestigationService(tmp_path) as service:
        run_id = service.create_investigation(_spec("paper"), _runtime(), {})["run_id"]
        service._task(run_id, "evidence_analysis", "extract", {"input_refs": [],
                      "selected_skills": [{"id": "patent-search-strategy", "instructions": "source supplied skill"}]})
        task = next(item for item in service.get_pending_tasks(run_id) if item["role"] == "planning")
        evidence_task = next(item for item in service.get_pending_tasks(run_id) if item["role"] == "evidence_analysis")
        assert "selected_skills" not in task["payload"]
        assert "selected_skills" not in evidence_task["payload"]
        _, _, request = _request(task, _runtime())
        assert "Packaged skill:" not in request["messages"][0]["content"]


def test_engine_provider_request_receives_the_frozen_skill_guidance(tmp_path):
    with InvestigationService(tmp_path) as service:
        run_id = service.create_investigation(_spec("patent"), _runtime(), {})["run_id"]
        service._task(run_id, "evidence_analysis", "extract", {"input_refs": []})
        task = next(item for item in service.get_pending_tasks(run_id) if item["role"] == "evidence_analysis")
        text = task["payload"]["selected_skills"][0]["instructions"]
        rpc = {"request": {"messages": [{"role": "user", "content": "extract these frozen facts"}], "max_output_tokens": 32}}
        _, _, body = _engine_provider_request(rpc, _runtime(), task)
        system = next(item["content"] for item in body["messages"] if item["role"] == "system")
        assert text in system


def test_managed_control_lists_and_reads_patent_skills_and_rejects_paths(tmp_path):
    from fastapi.testclient import TestClient

    with TestClient(create_app(tmp_path, token="skill-test"), base_url="http://127.0.0.1") as client:
        headers = {"x-session-token": "skill-test"}
        def call(action, payload):
            return client.post("/api/v1/control", headers=headers, json={"action": action, "actor": "test-agent",
                "request_id": action + "-request", "scope": {"workspace_id": "default", "library_id": "default", "collection_id": "all"},
                "payload": payload})
        listed = call("skills.list", {})
        assert listed.status_code == 200
        items = listed.json()["items"]
        assert len(items) == 20 and "skills.list" in READ_ACTIONS and "skills.read" in READ_ACTIONS
        skill_id = "mof-ca-patent-judgment"
        read = call("skills.read", {"skill_id": skill_id, "resource": "SKILL.md"})
        assert read.status_code == 200 and read.json()["item"]["text"].startswith("---")
        nested = call("skills.read", {"skill_id": skill_id, "resource": "scripts/validate_mof_sdi_xlsx.py"})
        assert nested.status_code == 200 and "validate" in nested.json()["item"]["text"]
        traversal = call("skills.read", {"skill_id": skill_id, "resource": "../../pyproject.toml"})
        assert traversal.status_code == 404


def test_help_search_exposes_the_skill_actions():
    matches = HelpLibrary().search("专利技能")
    assert any(item["source"] == "patent_skills.md" for item in matches)
