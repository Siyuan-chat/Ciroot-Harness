---
name: jp-patent-claim-design
description: "为日本专利设计或修改独立项、从属项与下位保护范围，检查必要限定、替代实施方式及最终产品的可检测性；适用于技术交底后的权利要求布局。"
---

# 权利要求设计

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 明确核心产品、未来实施方式、竞争方案和最低保护目标。按构成要件拆开已有请求项，保留引用关系、逻辑连接、条件和数值的实际含义。
2. 对每个特征问：它是否实现所述效果所必需？是否用于区别现有技术？是否有说明书依据？竞争者能否轻易替换？删除或上位概括后是否仍得到支持？
3. 按有依据的技术概念设计独立项，再将优选材料、工艺、区间及用途作为从属项候选。每一层都说明技术理由、依据和保留/排除的产品；不能为了“广”而变成愿望表述。
4. 同时评估物、制造方法等合适类别。涉及以制造方法限定产品时，核查当地关于product-by-process的规则，不沿用“实质就是方法项”的教学简化。
5. 为每个要件拟定取证路径：从可取得的出货产品测什么、用何方法、是否破坏样品、是否只能推定内部工艺。材料投料状态不等于最终结构或价态；不得为了方便取证把两者擅自等同。
6. 检查“及び／又は”“含む／からなる”、顺序、一时混合、用途、形状等限定。不能把它们当同义词替换。核对从属项继承的全部要件以及数值单位、分母、端点。

## 交付与验收

交付请求项草案、依存关系和“要件—依据—必要性—可检测方法—回避风险”表。对每个收窄候选写明会失去什么保护。申请后的改写须另完成原始记载和阶段性补正规则核查。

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
