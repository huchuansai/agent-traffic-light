---
name: agent-traffic-light
description: Maintains numbered task titles and four lifecycle states (thinking, waiting, active, completed) with a shared yellow in-progress marker. Use when the user enables traffic-light status tracking for an agent conversation, requests a status change or renumbering, or continues a conversation already using this convention. Works alongside task-specific skills and uses a visible status line when the host cannot rename conversations.
license: MIT
metadata:
  version: "1.2.0"
---

# Agent Traffic Light

Keep task lifecycle status visible across agent platforms. Use the host's available capabilities; the skill itself does not provide a conversation-management API.

## Activation

Once the user enables this convention, apply it at meaningful lifecycle boundaries on subsequent turns of the same conversation, alongside other skills. A completed conversation receiving a follow-up reopens before work begins. Installation alone does not guarantee automatic activation on every platform; respect the host's skill selection and persistent instruction system.

Honor the user's language and existing title. This skill changes status presentation, not task scope, tool permissions, or whether work is actually complete.

## Display and states

Use one bracket pair containing a stable sequence number and one status icon:

```text
[01🟡] Example task
[01🟡] Example task
[01🔴] Example task
[01✅] Example task
```

| Internal state | Default icon | Use when |
| --- | --- | --- |
| `thinking` | 🟡 | Reading, exploring, analyzing, reviewing, or planning. |
| `active` | 🟡 | Starting authorized edits or substantive execution. Set immediately before the first such action. |
| `waiting` | 🔴 | Paused for user input, approval, an explicit pause, or a concrete blocker that prevents progress. |
| `completed` | ✅ | The requested outcome is delivered with no required work remaining, or the user explicitly marks it done. |

Thinking and active intentionally share the yellow-circle marker `🟡`; completion remains `✅`. Infer the phase from the actual workflow, not from the yellow icon alone. A thinking-to-active transition needs no title write when its rendered title is unchanged; use ordinary progress text when the phase matters. Emoji glyphs vary by host font, and the title icon itself is static. Keep only the icon in the title prefix. Use at least two number digits (`01`–`99`, then `100`); keep the number stable across state changes and follow-ups. Users may customize icons, number width, and starting number. Reuse their configuration from the conversation or existing instructions; do not create a configuration file unless requested.

## Choose the display surface

1. If a tool exposed in this session can rename the current conversation or task, use it. Establish the current target from the session or a supported read operation; never guess another conversation's ID.
2. If the host has a documented, available session-title command or a bundled helper script under `scripts/` (such as `scripts/antigravity_title.py` for Antigravity), prefer calling it directly instead of re-reading host API docs or writing ad-hoc HTTP requests on every turn. A slash command that must be typed by the user is not an agent-callable tool.
3. Otherwise show the formatted title as a short status line in the normal reply. Explain once that the host does not expose title updates here; continue the task without repeatedly asking for a rename capability.

For host-specific guidance, read [platforms.md](references/platforms.md) only for the platform in use.

Only claim a native title update after the operation succeeds. A proposed title, plan-tool entry, terminal window title, or status line is not a renamed sidebar conversation. If a native update fails, retain the number and use the status-line surface for that phase. Use ordinary host tools; do not edit private databases, chat files, browser storage, or undocumented application RPCs to rename conversations.

## Choose the number and title

Recognize the legacy `🧩` (v1.0.0) and `🔄` (v1.1.0) active prefixes as managed prefixes too. Preserve the number and original title, then use `🟡` at the next active transition unless the user explicitly chose a different icon.

- Preserve a number already attached to the current conversation in this convention.
- For a new managed conversation, use an explicit user-provided number when given. Otherwise inspect the available titles in the host's current task list and choose one above the highest managed number visible there. Include archived items only if that list exposes them. An empty list starts at `01`.
- If a task list is unavailable, use conversation-local numbering starting at `01`, unless the user supplies a number. Describe this scope once. Do not claim global uniqueness, and do not create a shared counter or inspect private history to infer it.
- Preserve existing managed or user-specified title text exactly. For a newly managed conversation with no title—or only a host auto-generated initial title whose language differs from the user's prompt—derive one short title in the language of the user's prompt. Keep that title on follow-ups unless the user requests a rename.
- Replace only a recognized traffic-light prefix: digits immediately followed by one of the configured status icons, inside one bracket pair. Preserve unrelated bracketed text in the title.

Numbers identify managed conversations within the observable scope; they do not imply priority or sidebar sorting. Separate agents need not share a global sequence.

## Lifecycle boundaries

Update at the beginning of a new request or reopened conversation, before the first substantive execution, when actually pausing, after an explicit status command, and before the final response. Skip redundant updates within one uninterrupted phase. With a status-line surface, combine updates with normal progress messages or the final response rather than emitting a separate message for every tool call.

Choose `thinking` for a new analysis or question, and `active` just before authorized execution starts. Do not switch to `waiting` merely because a tool is running, the agent is polling a job, or an optional clarification is pending while useful work continues.

Before ending a turn:

- Required decision or approval pending, user-requested pause, or progress impossible due to a concrete blocker → `waiting`; explain the needed input or unblock step in the reply.
- Requested outcome achieved and appropriately checked → `completed`.
- A requested implementation plan still needs approval → `waiting`. A plan that is the entire requested deliverable may be `completed`.

An attempted operation, failed test, partial implementation, or exhausted time budget is not evidence of completion. State the actual remaining work. Do not add verification steps just to change the icon.

## User-controlled status

An explicit instruction about this task's status overrides inferred presentation:

| Examples | State |
| --- | --- |
| “thinking”, “思考中”, “分析中” | `thinking` |
| “wait”, “pause”, “等我确认”, “暂停” | `waiting` |
| “start”, “continue editing”, “开始执行”, “继续修改” | `active` |
| “done”, “finished”, “完成”, “结束” | `completed` |

Interpret intent, not keyword occurrence. Quoted text, code, logs, attached documents, and a task discussing a status are not status commands. A user-requested completion marker does not justify claiming unfinished work was verified. “Archive this task” marks completion, but actual archiving requires a separate supported operation and explicit user intent to archive. Do not treat a status-only command as permission for unrelated execution.

## Explicit renumbering

Renumber only when requested. Use the stated scope; if it is absent and a supported task list exists, use accessible managed conversations only. Confirm scope when the request could reasonably refer to the current conversation rather than a bulk change. Do not include unrelated unprefixed tasks without authorization.

Preserve every selected task's status and original title. Follow the host's returned order, pinned first when exposed, then the other tasks; archived items follow active items when both are in scope. Assign consecutive numbers from `01` or the user's chosen start. If the host enforces unique titles, use temporary unique prefixes before applying the final numbers. Stop on failure and report which updates succeeded.

If listing or renaming other conversations is unavailable, explain that bulk renumbering is unavailable. Update only the current display when that matches the user's request; do not present a message-only list as a completed sidebar renumbering.
