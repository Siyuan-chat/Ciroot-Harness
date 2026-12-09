---
name: jp-patent-office-action
description: "分析日本专利拒绝理由通知，逐项制定反驳、补正和补充证据方案并起草意见书；适用于新颖性、进步性及记载要件的审查应答。"
---

# 拒绝理由通知应答

## 使用边界

以日本专利实务为默认背景；其他国家需换用当地规则。先识别申请前、审查中或授权后，以及用户指定的权威版本。本技能提供工作方法，涉及实际法律判断、期限、费用或程序时，查当时适用的官方规则并记录来源与核查日；无法取得时标明具体未核实项，不用旧数字代替。

区分原始记载、实验事实、推断和待确认项。缺少数值、测量方法、日期或材料身份时不得补造。外部检索只使用已公开信息或经授权的检索内容，不上传未公开技术资料。完成用户授权的分析或草案；提交申请、放弃权利、对外发送文件另按用户授权执行。默认中文解释，正式文本遵循用户要求的语言。

## 工作方法

1. 收齐通知书、现行请求项、当初说明书/图面、引例和既往补正/意见书。辨别最初/最后拒绝理由、拒绝查定或审判阶段；从实际文件及适用规则确定期限，不照抄讲义60日。
2. 建立“理由编号—涉及请求项—适用规定—审查官认定—引例位置—认可/争议点—拟回应”表。把明确性、支持、可实施性、新颖性、进步性分别处理；不漏掉从属项或独立的拒绝理由。
3. 先复核审查官引文是否真的有该内容，再比较完整请求项。新颖性按单一公开组合；进步性分析差异、动机、阻碍因素、可预期性和效果，不只罗列“不同”。
4. 比较保持范围反驳、有依据地限定、补充数据/面谈、分案等方案。每项写明可解决的理由、证据强弱、保护损失和剩余问题。继续或终止权利化需反映业务要求，不能因困难擅自放弃或放任逾期。
5. 如补正，先对每一改动查原始依据和阶段性限制，再按补正后的同一版本起草意见书。区间限定可能同时解决一个问题并引入支持或新事项问题，需重新审视。
6. 日语意见书草案按“拒絶理由の概要—補正内容と根拠（該当時）—理由別の意見—結論”组织，事实与论证分开，引用具体段落。补充实验写清它解释的原始效果及比较局限。

## 交付与验收

交付应答方针、意见书草案、必要的补正对照与依据表。验收每个拒绝理由均有回应，意见书与最终请求项一致，期限及程序有实际来源，且没有把方案效果说成保证授权。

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
