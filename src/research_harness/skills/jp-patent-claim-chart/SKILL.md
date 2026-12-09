---
name: jp-patent-claim-chart
description: "把他社专利的有效请求项与具体产品逐要件对照，整理权利解释、审查经过、技术回避及无效证据方向；适用于自由实施初筛、警告函技术分析和要注意专利跟踪。"
---

# 他社专利对照与应对

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 固定目标国家、制造/销售等行为、产品版本、分析日期、专利族及当前权利状态。核对有效请求项及补正/订正；公开文本不能代替最终授权范围。无法读到当前状态时标明未核实。
2. 逐项展开独立项和继承全部限定的从属项。根据请求项、说明书/图面及相关审查经过解释术语；实施例不是可自动加入的额外限定。
3. 制作“请求项/要件—解释与来源—产品事实与证据—满足/不满足/未知”表。资料缺少不能判作不满足；结构图、配方、样品分析等要能定位。
4. 分别报告各请求项的文言对应。某从属项不满足不等于独立项回避；有一要件不满足时，只能作相应文言判断，必要时另核查均等、间接侵害等问题，不能直接宣告自由实施。
5. 把技术回避、寻找无效资料、许可/购买、停止相关实施和先使用证据作为按实际情况比较的方案。无效候选不是已生效的无效决定；自社取得专利也不等于无他社权利障碍。
6. 无效资料路径检查公开日期、完整技术组合、记载问题及补正历史。信息提供、异议、无效审判等具体程序按当前状态与官方要求核查，不复制教材费用或资格表。

## 交付与验收

交付逐项对照、解释争点及证据获取清单、可行应对候选。技术回避案须重新对照所有相关独立项与继承限定，并记录尚未覆盖的专利族/国家/未知参数。单件核查不包装成全市场自由实施结论。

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
