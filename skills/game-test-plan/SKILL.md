---
name: game-test-plan
description: "游戏测试计划专项：把指定需求、版本和风险转成最小可执行用例与证据要求；只做计划和覆盖分析，不冒称测试已运行或代写游戏修复。"
metadata:
  role: task
  owner: game-qa
---

# Game Test Plan

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/qa-protocol.md` and `references/evidence-protocol.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Exact target/requirements, promised device/input, changed scope, existing findings and available execution/observation tools.

Deliver the planning section of the owner's QA Record; plan completion is not test completion. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Identify accepted criteria and the changed closure. Separate required coverage, approved omissions and genuinely inapplicable behavior; retain existing IDs.
2. Choose cases that can disconfirm the risky behavior: pre-state, action, expected state/feedback, reset and actual executor/environment.
3. Distinguish executable assertions, rendered/audio inspection and player observation. Prepare only relevant invalid/repeated/recovery and KEEP cases.
4. Map each case to an existing runner or bounded manual procedure, evidence location, responsible executor and missing prerequisites. Reuse current evidence with its exact scope.
5. Deliver the smallest plan/coverage section in the existing QA record. Mark planned but unexecuted checks NOT_RUN and state the next execution action.

## Boundaries

Do not run a full test suite merely to write a plan, change game sources, mandate CI/frameworks, or turn a written case into PASS. Other QA task entries are optional execution methods, not mandatory next stages.

Execution remains NOT_RUN until the planned checks actually run; no runtime helper is required just to author the plan. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

