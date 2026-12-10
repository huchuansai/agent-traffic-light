# Examples, visible effects, and real results

[简体中文](EXAMPLES.zh-CN.md) · [Back to README](../README_EN.md)

## Start in three steps

1. Install the skill with the command below, or import the release ZIP through your client's Skills interface.
2. Start a conversation and ask the agent to enable `agent-traffic-light`.
3. Give it your normal task. Look for the numbered title or a short status line in the conversation.

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

The CLI needs Node.js 22.20+. The installed skill itself has no runtime dependency. For user-wide installation, add `-g`; without it, the default is project scope.

## The four symbols

![Four state shapes and meanings](images/states-en.svg)

| Emoji | Shape | State | Practical example |
| --- | --- | --- | --- |
| 🟡 | Yellow circle | Thinking | Reading an error log and locating the relevant code. |
| 🔴 | Red circle | Waiting | A requested approval is pending before editing. |
| 🟡 | Yellow circle | Active | Editing files, running an authorized command, or publishing a requested release. |
| ✅ | Green rounded square with a check | Completed | The requested result is delivered, with the checks described honestly. |

The numbers in the examples below are illustrative. Keep a number already attached to the conversation. Without a task-list capability, new numbering is conversation-local rather than global.

## Worked example: review, approval, and execution

This is a copyable walkthrough, not a captured client conversation. It deliberately includes an approval boundary so all four states can be seen.

**Send:**

```text
Enable agent-traffic-light for this conversation.
Review this project's README and propose three useful improvements.
Wait for my confirmation before editing files.
```

**What you see while it reads:**

```text
[42🟡] Improve the README
```

**When the proposal is ready:**

```text
[42🔴] Improve the README
The proposal is ready. I am waiting for your confirmation before editing.
```

**Then send:**

```text
Confirmed. Apply the proposed improvements, check the changed links,
and tell me what changed.
```

**Before the first edit, then after delivery:**

```text
[42🟡] Improve the README
[42✅] Improve the README
```

The number and title text remain stable. Only the status icon changes.

![Lifecycle with an optional approval pause](images/lifecycle-en.svg)

## What changes in the interface

### A native title tool is available

The host's existing task or conversation title changes, for example:

```text
Before: [42🟡] Improve the README
After delivery: [42✅] Improve the README
```

Thinking and execution share 🟡, so that phase transition leaves the visible title unchanged. A native title update is needed when the visible marker changes, such as on completion. No extra status line is needed when the title update succeeds. Use the actual title tool exposed in this session; the platform name alone does not establish that tool's availability.

### The host has no title tool

The agent explains the display choice once, then uses a normal message:

```text
This session does not expose title updates; I will show status in the conversation.

[01🟡] Improve the README
I am reviewing the current documentation.
```

The sidebar title stays under the host's control. A status line does not require a UI plugin or a chat database edit. This is the portable display that WorkBuddy, Cursor, Antigravity, and other hosts can use when their session lacks a rename operation.

## Useful tasks you can try

| Task | Copyable prompt | Expected behavior |
| --- | --- | --- |
| Read-only investigation | “Enable agent-traffic-light. Explain this function and its callers; do not edit files.” | 🟡 during analysis, ✅ after the requested explanation. |
| Fix a reproduced problem | “Enable agent-traffic-light. Reproduce this error, make the smallest fix, and run the checks allowed by this project.” | 🟡 to understand, 🟡 before execution, ✅ after delivery; report failed or unavailable checks. |
| Approval before changes | “Give me an implementation plan, then wait for my approval before implementing it.” | 🟡 to plan, 🔴 while required approval is pending. |
| Office document workflow | “Turn the meeting notes I provide into an action list. Propose the structure first, then wait for my confirmation before saving the file.” | 🟡 to read, 🔴 for the requested confirmation, 🟡 to save, ✅ after delivery. |
| Plan as the full deliverable | “Only give me a plan; implementation is outside this task.” | 🟡 to plan, ✅ after delivering the plan. |
| A user-requested pause | “Pause this task and wait for me.” | 🔴; stop task work. |
| Follow-up after completion | “Continue investigating the previous result.” | Reopen with 🟡 and keep the number and title. |
| Custom icon | “Use 🚧 for active work, keeping the other state meanings.” | Subsequent active labels use 🚧. |
| Explicit numbering | “Use number 12 for this conversation.” | Use `[12…]` while preserving the title. |
| Scoped renumbering | “Renumber this project's managed conversations from 01.” | Rename only that scope if listing/renaming tools exist; otherwise explain the limitation. |

Status words inside source code, quotes, logs, or attached documents do not override the user's task state. A running command is not automatically waiting. If a required check fails and work remains, it is not completed.

## WorkBuddy: import and start

1. Open [the release](https://github.com/huchuansai/agent-traffic-light/releases/latest).
2. Download **`agent-traffic-light-v1.2.0.zip`** under Assets, rather than GitHub's automatically generated source-code ZIP.
3. Use WorkBuddy's Skills → Add/Import interface to import the package. Exact menu labels may vary by client version.
4. In a new conversation, send: “Enable agent-traffic-light for this conversation. Start by showing the current task's status.”
5. If the session has no title tool, use the status line described above.

To use the convention in future conversations, add this to the host's persistent instructions if desired:

```text
Apply the installed agent-traffic-light skill at the start of each task and
at lifecycle boundaries, alongside task-specific skills.
```

## Observed use cases

These are records from the author's setup on **2026-12-10**, separate from the illustrative walkthrough above.

### 1. Updating the actual Codex CLI

**Request:** check whether the installed CLI is current and update it if necessary.

This task used native title operations with conversation number 189 and progressed through thinking, execution, and completion. It predates the active-icon update; the display below maps those three phases to current v1.2.0 formatting:

```text
[189🟡] 检查并更新 Codex CLI
[189🟡] 检查并更新 Codex CLI
[189✅] 检查并更新 Codex CLI
```

The original Chinese task title is preserved, while the active icon uses the current convention. This is a formatted historical example, not a verbatim historical transcript, client screenshot, or independent test in every host.

**Observed result:** the npm installation changed from `0.164.0` to `0.175.0`; `codex --version` returned `codex-cli 0.175.0` and the help command started normally. No approval pause was needed, so this task did not need a red state. These are historical versions, not a claim about today's latest release.

### 2. Installing this skill from its public repository

**Executed:**

```sh
npx skills@1.10.1 add huchuansai/agent-traffic-light \
  --skill agent-traffic-light -a codex cursor antigravity codebuddy -y
```

**Observed result:** the CLI found one skill and completed installation into an isolated project. Codex, Cursor, and Antigravity used `.agents/skills/agent-traffic-light`; CodeBuddy received a link to that directory. The installed instructions and platform reference matched the source. A later `skills list --json` reported the skill as `tracked` with source `huchuansai/agent-traffic-light`.

This verifies the installation path. It does not establish that each client was launched or that each offers a native title tool. The full scope of completed checks is recorded in [VALIDATION.md](VALIDATION.md).

### 3. Publishing a downloadable skill package

**Observed result:** the public repository, v1.2.0 release, import ZIP, and SHA-256 file are available. [The packaging workflow](https://github.com/huchuansai/agent-traffic-light/actions/runs/48552259733) completed successfully, and the published ZIP digest matched the local package.

![Actual public repository screenshot, with the Public badge visible](images/github-public.jpg)

![Actual published release screenshot, showing the import ZIP and checksum](images/github-release.jpg)

The captures show real GitHub pages. They do not depict an Antigravity, Cursor, or WorkBuddy application window. [Image provenance](images/README.md) distinguishes screenshots from illustrations.

## If you do not see a light

- Confirm the skill appears in your client's skill list; reload skills or start a new conversation using the host's supported mechanism.
- Explicitly ask to enable `agent-traffic-light`. Installation and automatic activation are separate host capabilities.
- Look for a conversation status line when native title updates are unavailable.
- Enable one traffic-light manager for the conversation if the old Codex-specific skill is also installed.

No client restart, plugin installation, or permission expansion is required by this skill itself.
