# Patent skill integration acceptance

Scope: the 20 bundled skills, managed control/MCP discovery, and guidance in existing investigation tasks. This change does not establish real-model research quality or native desktop installation acceptance.

Required checks:

- All 20 unique skills and their referenced resources can be read from the installed distribution.
- Authenticated managed control exposes the catalog and skill/resource reading; unknown IDs and traversal paths fail.
- New patent tasks freeze relevant instructions and content hashes. Reopening a task retains its original text; paper-only tasks do not select patent guidance.
- API prepared requests/context receipts and external ModelTasks use the frozen guidance without changing output schemas or research budgets.
- Japanese writing and MOF-specific selection respect the confirmed specification rather than retrieved evidence text.
- Existing investigation, context, model API and managed control regressions pass.
- The package contains no internal teaching documents, personal project defaults or local absolute paths.

## Resource checks

2026-12-09: 20 unique catalog entries and 44 resource files; Markdown relative links resolve; all four bundled Python helpers parse and return `--help` successfully. Targeted private-path/default-marker scan returned no matches. These checks concern packaged resources, not execution of a real workbook review.

## Independent fixed-candidate verification

Code candidate `335867e` plus the bundled resources: 127 passed, 1 skipped on Windows / Python 3.12. The skipped existing engine test requires a frozen local runtime and embedding cache that are absent in this environment.

The run included `test_patent_skills_integration`, `test_harness`, `test_investigation_contracts`, `test_gui_api_conversation`, `test_gui_golden_demo`, `test_gui_overview`, `test_investigation_c1`, `test_investigation_epo`, `test_investigation_model_api`, `test_investigation_reporting`, `test_provider_profiles`, `test_investigation_context`, `test_investigation_report_data`, `test_golden_demo`, `test_gui_control`, and `test_research_engine_gateway` (all under `tests/`, executed with `python -m pytest -q`). Windows TestClient requires execution outside the restricted socket sandbox; temporary files stayed in the checkout's `.tmp` directory.

A wheel built with `python -m pip wheel --no-deps --no-build-isolation .` was loaded directly through isolated Python (`-I`), with the module path checked to originate inside the wheel: 20 skills and all 43 readable resources passed, 44 bundled files including the catalog, no bytecode cache included. A separate reopen check changed the in-memory catalog after creating a task, reopened the persisted investigation, and verified that both the returned ModelTask and API request retained the original instruction text.

These are offline integration and packaging results. No paid model calls, live patent-source queries or scientific/legal outcome acceptance were performed.
