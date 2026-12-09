---
name: jp-ip-evidence-preservation
description: "整理研发、实施准备、生产销售和技术变更的证据，建立日本先使用权、公知公用及秘密技术管理的证据清单；适用于申请前保密路线和他社专利争议准备。"
---

# 先使用与秘密技术证据保全

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 先区分证明目的：独立开发/发明贡献、相关日期前实施或事业准备、此前公开，还是秘密管理。相同资料对不同目的的证明力不同。
2. 按技术和产品版本建立时间线，关联研发记录、设计图、业务决策、采购/设备订单、生产批次、样品、销售凭证与工程变更。保留旧版与变更日期；同名产品不能推定技术一直相同。
3. 先使用分析核对独立来源、相关日期时日本国内的主体和实施/事业准备状态、当时发明与业务目的及后续变化。发明完成或早期实验本身不自动满足事业准备；也不能机械把记录断点判作权利不存在。
4. 公知公用分析另核对公开对象、保密义务、内容可获知性和日期。不能从“曾销售”直接推定内部工艺全部公开；保密下交付的材料也不能当公开资料。
5. 建立证据台账：ID、原件位置、版本/样品批次、形成日期及证明来源、保管人、证明事项、缺口。原件保持完整，后制整理稿注明整理日期；哈希证明一致性，不证明过去存在或技术事实真实。
6. 时间戳、公证等按目的选择并核查实际服务/法律效力。今天取得的日期证明不能倒推出多年以前存在。保密路线另列秘密信息范围、负责人、访问权限、标记、对外披露记录和持续维护措施。

## 交付与验收

交付时间线、证据台账和具体收集任务（谁、取哪份记录、证明哪件事）。确认每项主张有对应证据或明确缺口，不以“资料很多”代替证明；未经授权不删除旧版或改变保管权限。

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
