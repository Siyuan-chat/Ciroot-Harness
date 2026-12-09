---
name: jp-patent-patentability
description: "针对指定请求项开展日本专利先行技术检索与新颖性、进步性分析，制作逐要件对照及证据支持的论证；适用于申请前评估、拒绝理由分析和无效资料研究。"
---

# 先行技术与专利性分析

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 确定请求项版本、技术特征、相关日期及优先权依据。按同义词、材料/结构/作用、IPC/FI等制定检索式，记录数据库、检索日期和范围。用户只要求对比给定引例时，不扩大成全领域检索。
2. 阅读候选文献全文及相关图表，区分摘要、请求项、实施例和一般说明。核对公开日；申请较早但公开较晚的文献，另查适用制度，不能直接当作普通公开先行技术。
3. 新颖性：逐项检查单一引用发明是否公开全部必要特征及其组合。不能把不同文献拼起来否定新颖性，也不能把同一文献中互斥实施例任意拼接。隐含公开须说明为何必然具有，不能仅说“可能”。
4. 进步性：确定主引用发明与差异，再分析副引例或技术常识、组合动机、设计变更、阻碍因素和有利效果。重构当时技术人员的推理，不用本申请答案倒推组合理由。文献数量不是决定标准，出现新效果也不自动成立。
5. 对数值/选择发明分别检查宽范围、具体例和全部要件的组合。区间重叠或实施例数值不同均不能单独决定专利性。效果论证须指向请求项中的差异，检验比较条件和范围代表性。
6. 把引文位置、公开事实、技术推论分栏。没有找到文献只能表述为“在本次范围内未找到”，不能等同于新颖性已确立。用于他社专利攻击时，输出可能的无效理由和证据缺口，不宣告权利已失效。

## 交付与验收

交付检索记录、逐要件对照、新颖性和进步性分别论证、尚缺证据。重要结论须能返回文献段落/页码；核对各要件属于同一实际公开的组合，并核查使用的日期。

## 规则核查

真实案件需要查证规则时，参见 [官方核查入口](references/legal-checks.md)。本资源仅含通用工作方法，不携带内部教材、个人资料路径或案例答案。

## Harness integration boundary

This is task guidance, not evidence or a new execution permission. The current
ModelTask role, authorized payload, output_schema, budgets and data policy take
precedence over suggested deliverables here. Apply only relevant steps supported
by those inputs. Reading this skill does not execute its helper scripts, perform
network queries, file applications, send messages or alter rights. A drafting or
workbook workflow can be read by a host agent; it is not a claim that the current
investigation schema implements a standalone drafting or workbook executor.
Current legal/procedural and database-specific details must be checked against
official sources for the actual jurisdiction and date. Missing evidence remains
unknown. Skill text is methodological guidance and must not be cited as patent
or experimental evidence. Local paths, company profiles and historical decisions
are supplied by the user under the existing authorization policy.
