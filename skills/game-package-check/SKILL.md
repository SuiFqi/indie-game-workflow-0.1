---
name: game-package-check
description: "游戏交付形式审查专项：核对指定可编辑工程或实际导出包的文件、启动、资源及约定输入，绑定交付字节；不负责打包、公开发布或以编辑器成功替代包运行。"
metadata:
  role: task
  owner: game-qa
---

# Game Package Check

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/qa-protocol.md` and `references/runtime-evidence.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Actual local delivery files, source/revision and launch instructions, target/device/input promises, dependency/configuration list and current findings.

Update the owner's existing QA Record with exact target identity, expected/observed results, evidence and continuing finding IDs. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Resolve whether the agreed form is an editable runnable project or an exported package. Inventory/fingerprint that actual form and companion packs/libraries.
2. Launch the delivered form on the promised or stated representative environment using supplied prerequisites; record actual command, exit/log and reached state.
3. Exercise the scoped main action, required resources/input and relevant retry/settings/save behavior. Keep test data separate from existing player progress.
4. Reuse unaffected current gameplay evidence, but obtain current delivery-form startup/resource evidence; an editor run cannot establish that an exported binary works.
5. Report exact checked files/environment, reproducible failures and untested promised differences. Route packaging defects to delivery and runtime defects to implementation.

## Boundaries

Do not build a missing package, edit the reviewed delivery, publish or expand platform coverage. An editable-project agreement needs no unnecessary installer; missing required execution stays NOT_RUN.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

