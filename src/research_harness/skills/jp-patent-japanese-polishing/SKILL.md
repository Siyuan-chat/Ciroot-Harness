---
name: jp-patent-japanese-polishing
description: "润色日本专利说明书及意见书的日语，消除长句、指代、助词和并列歧义，为翻译准备清楚文本，同时保持技术含义与权利范围。"
---

# 专利日语与翻译前整理

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 确定目标段落及需要保留的术语、数值、句式和请求项格式。先理解谁做什么、作用对象、顺序、条件、因果及并列关系，再修改表达。
2. 用写作手册七类问题检查：适当分句；补足可确认的主语/宾语；靠近修饰语与被修饰语；统一并列形式；用标点显示结构；删除重复；明确多义词与指代。
3. “これ／それ／もの／こと”换成有确定出处的对象。未知主语或测量基准不得靠润色补出；列出歧义和待确认含义。
4. 检查「で／に／から／まで」「及び／又は」「含む／からなる」「少なくとも」「好ましくは」等是否改变条件或范围。技术术语可统一，逻辑连接与开放/封闭表述不可任意同义替换。
5. 请求项不机械按普通文章拆成多句；先保留同一请求项及引用关系。正文长句可分解工序并补明确指代，但不能改变顺序、并行关系或可选性。
6. 为翻译准备术语对应和容易误译的词；不凭语言常识把氧化物改成金属、吸收改成吸附，或把“观察到”强化为“证明”。

## 交付与验收

按用户要求提供修订文本或修订模式文件；有实质歧义时附“原文—修改—含义是否改变—待确认”。逐项回读材料、数值、否定、顺序、条件和引用关系。纯表达改动与技术/范围改动分开说明。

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
