---
name: jp-patent-invention-disclosure
description: "从实验记录、研发报告和技术方案整理日本专利发明提案与技术交底，识别课题、解决手段、效果、发明贡献和缺失证据；适用于申请前的发明把握与代理人沟通准备。"
---

# 发明挖掘与技术交底

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 从用户材料提取现有技术、实际改变的技术特征、解决的问题、效果及证据。把“希望性能提高”与已经具体化的解决手段分开；保留尚未解释的机理，不把机理假设写成实验发现。
2. 建立“现有方案—本方案—差异—效果—证据位置”表。先行技术未调查时写成待检索的技术交底，不能认定已有新颖性。既有自社专利也要核对适用范围与公开日期。
3. 找出产生效果的候选必要特征和可选条件。分别考虑材料/产品、制造方法、使用或测定方法；不要因为研究从工艺出发就只交付工艺方案。
4. 汇总真实配方、制备过程、测量定义、实际样品值、比较例、失败或边界条件。最佳单点不能直接代表整个范围；提出需要补充的证据及其用途。
5. 按“谁在何时提出什么具体技术构思、谁如何具体化、对应哪一特征”整理贡献记录。一般管理、提供资金、按指令做常规分析不自动等于发明贡献；职务、署名、发明者和权利归属分别判断，不擅定持分。
6. 形成可与知财担当或代理人讨论的交底稿；使用通行技术名称，附最低保护目标与可接受的替代方案。

## 交付与验收

交付技术交底稿、差异与证据表、必要的补充问题；用户有提案模板时沿用。验收时确认每个效果都有来源、每个拟保护特征有实际方案、发明贡献与所有权没有混淆。无实验依据的内容明确为方案或假设。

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
