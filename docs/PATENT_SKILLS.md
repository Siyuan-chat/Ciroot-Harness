# Bundled patent skills / 专利技能 / 特許スキル

## 中文

CirootHarness 随程序提供 20 项专利技能：12 项日本专利申请、审查与知识产权实务技能，5 项通用专利调查技能，以及 3 项 MOF/PCP CA/SDI 技能。完整目录位于 `src/research_harness/skills/catalog.json`。

通过 managed control / MCP 的 `skills.list` 查询目录与资源名；使用 `skills.read` 并指定 `skill_id` 读取技能，`resource` 默认为 `SKILL.md`，也可指定目录返回的参考资料或脚本名。读取脚本不会执行脚本。

新建专利调查任务按角色选取少量相关技能，并在任务 payload 中保存指令原文和 SHA-256。API 模型与外部 agent 使用同一份任务上下文；已有任务保持原样。纯文献调查不自动加载专利技能。写作角色仅在报告语言包含日语时加载日语润色；MOF 判断仅在已确认研究主题明确涉及 MOF/PCP 时加载。

| 调查角色 | 自动加载的方法 |
| --- | --- |
| planning | 检索策略 |
| patent_search | 检索策略、法律状态与审查历史 |
| evidence_analysis | 专利阅读、实验与效果证据 |
| verification | 新颖性与进步性分析 |
| synthesis | 专利布局分析 |
| writing | 日本专利日语润色（限日语报告） |
| business_judgment | MOF/PCP CA 判断（限相关主题） |

其他技能通过目录按需读取，供外部 agent 处理技术交底、请求项设计、说明书、拒绝理由、补正、申请策略、要件对照、证据保存和共同开发等任务。技能不改变现有调查输出协议，也不自动新增申请提交、独立起草或工作簿编辑服务。方法不是研究证据；法律结论仍需核对当时有效的官方资料，真实查询和模型调用仍沿用现有授权与预算。MOF 筛选优先按历史判断与具体业务重叠，不因知名材料名或大企业申请人就标为重要。

## English

The distribution includes 20 patent skills: 12 Japanese patent/IP practice skills, five general patent research skills, and three MOF/PCP CA/SDI skills. Use managed control / MCP `skills.list` to discover IDs and resources, and `skills.read` with `skill_id` and optional `resource` (default `SKILL.md`) to read them. Reading a helper script does not execute it.

New patent investigation tasks freeze the selected instructions and SHA-256 in their payload, shared by API models and external agents. Existing tasks are unchanged. Literature-only tasks do not select patent guidance. Role mappings cover planning/search, publication and experimental evidence, patentability, landscape synthesis, Japanese polishing for Japanese reports, and MOF judgment for explicitly relevant topics. The remaining skills are available for explicit reading.

Skills provide methodology, not research evidence or new filing, drafting, or workbook execution services. Existing schemas, permissions and budgets remain authoritative. Verify current official sources for legal conclusions. MOF importance depends on historical decisions and concrete business overlap rather than famous materials or applicants.

## 日本語

日本の特許・知財実務 12 件、一般的な特許調査 5 件、MOF/PCP の CA/SDI 3 件、計 20 件のスキルを同梱しています。managed control / MCP の `skills.list` で ID とリソース名を確認し、`skills.read` に `skill_id` と任意の `resource`（既定値 `SKILL.md`）を指定して読み込みます。スクリプトの読込みだけでは実行されません。

新規の特許調査タスクでは、役割に応じた指示本文と SHA-256 を payload に保存し、API モデルと外部 agent が同じ内容を使用します。既存タスクは変更しません。文献のみの調査では自動選択しません。日本語推敲は日本語レポート、MOF 判断は確定した研究テーマが MOF/PCP に関係する場合に限ります。その他のスキルは必要に応じて明示的に読み込めます。

スキルは方法論であり、調査の証拠ではありません。出願、独立した起草、Excel 編集の自動実行サービスを追加するものではなく、既存の出力形式・権限・予算に従います。法的判断には最新の公的資料を確認してください。MOF の重要度は既往判断と具体的な事業との関係で判断します。
