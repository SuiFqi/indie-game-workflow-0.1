---
name: game-evidence-check
description: "游戏证据复核专项：核对指定记录的版本、源码/证明文件指纹、验收覆盖与执行来源；用于过期截图或假通过检查，不默认重跑游戏或授予 Gate PASS。"
metadata:
  role: task
  owner: game-qa
---

# Game Evidence Check

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/evidence-protocol.md` and `references/runtime-evidence.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

The exact evidence/receipt, accepted criteria and target source/build, environment claims, producer/reviewer identity and existing findings.

Update the owner's existing QA Record with exact target identity, expected/observed results, evidence and continuing finding IDs. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Identify what each evidence item actually claims: file identity, command completion, executed logic, visual/audio inspection or player observation.
2. Check required source/proof inventory and raw records. Use the bundled hash checker where applicable; inspect gaps or unlisted relevant dependencies instead of treating CURRENT as complete coverage.
3. Compare current target bytes and stated environment with the recorded source/build. Changed/deleted proof or consumed input cannot support current acceptance without affected revalidation or justified no-impact evidence.
4. Check executed-case counts and diagnostics for claimed test PASS; check actual image viewing/observer records for visual claims. A stamp or file presence does not prove either.
5. Record supported claims, stale/missing/uncertain items and the minimum re-run/re-inspection owner. Reuse existing finding IDs; leave authorization/Gate decisions to their owners.

## Boundaries

This task reviews evidence; it does not silently regenerate or rewrite it, change the reviewed game, fabricate observations, or launch a full suite merely because one receipt is stale.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

