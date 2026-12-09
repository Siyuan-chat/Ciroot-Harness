---
name: jp-patent-specification
description: "依据技术交底起草日本专利说明书，或检查请求项、正文、实施例及图表的明确性、支持与可实施性，特别适用于材料、化学和参数发明。"
---

# 说明书起草与实质检查

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 先确定是起草、审查草案还是修订指定文件。以用户最终版本为输入，保留范围外改动；申请后修改须保留当初文本作为独立依据，不能把最新修订稿当作原始公开。
2. 起草时建立技术领域、背景、课题、手段、效果、实施形态、实施例/比较例、图表的对应关系。复核每个请求项要件在正文中如何定义、怎样实现、由哪些数据或技术说明支持。
3. 明确性检查：术语指向、材料身份/化学形态、数量与单位、质量分数分母、干湿基准、粒径统计口径、测定方法、端点及选择关系。遇“约”“高温”等按上下文和技术常识判断实际范围，不机械删除。
4. 支持检查：从有限样品推广到所有材料、整个区间或所有用途的依据是什么？把“文字中出现过”与“足以支持该范围”分开；只写一个假说不当然补足支持。
5. 可实施性检查：技术人员能否根据公开和相关技术常识实施所要求的发明？核对关键工序、原料、设备/方法、前处理、测量条件和结果。保护know-how不能成为隐瞒必要实施条件的理由。
6. 对照原始记录检查例号、样品号、配方合计、范围与实际值、试剂、图表轴及效果表述。纯文字修正可直接做；涉及实验事实、范围或材料身份的改变，附依据，缺依据时保留待确认。

## 交付与验收

交付草案或修订稿，以及必要的“位置—原文—问题类别—证据—建议—待确认记录”表。按阻碍申请的实质问题优先。核实计算和交叉引用；任何数值或事实改变均可追溯。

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
