---
name: jp-patent-amendment-review
description: "审查日本专利补正方案的当初记载依据、新事项风险、范围损失和阶段限制，并比较分案方案；适用于审查中修改请求项及授权路径选择。"
---

# 补正依据与分案检查

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 固定三份文本：当初提交文本、补正前有效文本、拟补正文本。确认优先权及分案链、程序阶段和实际日期。原始文件缺失时可列候选问题，不能判定补正合规。
2. 逐个标识新增、删除、替换、组合和引用关系变化，映射到当初段落、请求项或图面。只在不同位置分别找到词语，并不等于该组合被公开。
3. 按当初记载整体及当时技术常识判断是否引入新的技术事项；对隐含依据说明推理。不得把实施例局部特征脱离其关联条件任意上提。
4. 数值改动检查端点、连续范围、单位、测量方法、上下限关系及技术意义。两个孤立数值不自动成为两端区间；收窄也不自动满足新事项规则。删除“约”、改材料名称或改为最终产品参数均需检查。
5. 查适用阶段的补正目的、特別な技術的特徴変更、独立特许要件等限制；不能仅满足“不新增事项”就认为所有补正可提交。把实体依据与程序资格分别列出。
6. 分案候选核对原申请公开、亲子请求项区分、日期利益及适用时机。比较保留核心范围、先取得部分权利与未来产品覆盖的价值；分案不是补入新技术的渠道。

## 交付与验收

交付“改动—当初原文/位置—整体公开与关联条件—程序限制—范围影响—判断”表及备选文本。判断分为依据充分、存在争议、缺少依据，逐项写理由。未确认实际程序条件的方案标为待核查。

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
