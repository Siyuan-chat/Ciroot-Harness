---
name: jp-patent-experiment-evidence
description: "为材料和化学专利设计实施例、比较例、数值边界与引例复现实验，审查数据能否支持请求项和效果主张；适用于申请准备和审查中的追加实验规划。"
---

# 专利实验与效果证据设计

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 把待证明事项写清：差异特征、目标效果、拟主张的范围、最相关先行方案。先用已有记录建立样品—条件—结果表，注明实际测量与计划值。
2. 判断当前比较能证明什么。多个因素同时改变时不能把效果归因给其中一个；允许用多因素实验分离影响，不把“单变量”当所有研究的唯一合法设计。
3. 按论证需要安排基准/引例复现、单特征移除或替换、候选范围内部及上下限附近、必要的范围外对照。先验证引例条件确实可复现；对设备和条件差异说明影响。
4. 根据波动、效应大小及测量误差决定重复和统计方法；不设无依据的统一样本数。参数必须给出单位、基准、仪器/标准版本、前处理和计算方法，原始数据与汇总值关联。
5. 范围数据支持不能简化为两端有点或必须突变；结合技术理由、全范围效果和具体发明类型判断需要的证据。不同气体、不同温区或不同测试方法的结果不得直接混比。
6. 审查阶段先标明当初公开中的效果依据。追加数据可能用于解释或补强已有记载，不能自动补足当初缺失的发明内容、支持或可实施性；是否可参酌按适用审查基准核查。

## 交付与验收

交付“证明事项—样品/对照—固定与变化因素—测量—预定判断方法—现有缺口”实验矩阵。结论仅使用实际数据；计划的结果栏留空。若用户未授权实验执行，交付计划而不宣称已验证效果。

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
