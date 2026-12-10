# Agent Traffic Light

[简体中文](README.zh-CN.md) · [Examples & real results](docs/EXAMPLES.md) · [Skill instructions](skills/agent-traffic-light/SKILL.md) · [MIT](LICENSE)

![Four status symbols: yellow circle for thinking, red circle for waiting, green puzzle piece for active work, and green check box for completion](docs/images/states-en.svg)

A **public, open-source** Agent Skill for numbered task titles and visible lifecycle status. [Browse the repository](https://github.com/huchuansai/agent-traffic-light) or [download the import package](https://github.com/huchuansai/agent-traffic-light/releases/latest).

## What each light means

| Symbol | Shape | State | Meaning | Example title |
| --- | --- | --- | --- | --- |
| 🟡 | Yellow circle | `thinking` | Reading, investigating, or planning before execution. | `[42🟡] Improve the README` |
| 🔴 | Red circle | `waiting` | Paused for required input, approval, an explicit pause, or an unblock. | `[42🔴] Improve the README` |
| 🧩 | Green puzzle piece | `active` | Carrying out authorized edits or substantive actions. | `[42🧩] Improve the README` |
| ✅ | Green rounded box with a check | `completed` | The requested outcome is delivered and appropriately checked, or the user explicitly marks it done. | `[42✅] Improve the README` |

These are the actual default emoji. Their appearance varies with the operating system and font; the state illustrations use simplified vector shapes. Users can change the icons without changing the four state meanings.

One conversation might look like this over time:

```text
[42🟡] Improve the README     thinking
[42🧩] Improve the README     executing
[42🔴] Improve the README     waiting
[42✅] Improve the README     completed
```

`42` is an example, not a required starting number. Keep the same conversation number while its status changes. Customize icons, resume completed tasks, or explicitly renumber a supported task list.

![Lifecycle illustration: thinking leads to active work and completion; a required decision can pause active work and return to it after confirmation](docs/images/lifecycle-en.svg)

Waiting is an optional branch, not a required stage. A long-running tool can stay active. A failed check does not become completed automatically.

## Install

With Node.js **22.20 or later**, run the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

Choose your agent and project/global scope in the installer. To target common agents directly:

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -a codex cursor antigravity
```

Add `-g` for a user-wide installation. The skill itself is Markdown and has no Node.js, Python, plugin, account, or network dependency at runtime.

For WorkBuddy, import the **`agent-traffic-light-v1.0.0.zip` skill package** from [Releases](https://github.com/huchuansai/agent-traffic-light/releases) through its Skills → Add/Import interface. The package contains `agent-traffic-light/SKILL.md` and its reference. Use your client version's documented importer; CodeBuddy also documents `.codebuddy/skills/` for project skills.

Manual installation: copy `skills/agent-traffic-light/` to your host's documented skills directory. Do not copy the old `codex-traffic-light` alongside it if both would manage the same conversation; enable one status manager.

## Use

After installation, paste this into a conversation in a project with a README:

```text
Enable agent-traffic-light for this conversation.
Review this project's README and propose three useful improvements.
Wait for my confirmation before editing files.
```

Expected effect: 🟡 while reviewing, then 🔴 when the proposal is ready and the agent needs your confirmation. Your existing conversation number and title are preserved. If no title exists, the agent derives a short title from the task.

Then reply:

```text
Confirmed. Apply the proposed improvements, check the changed links,
and tell me what changed.
```

Expected effect: 🧩 before the first edit, then ✅ after delivery and the relevant checks. With a native title tool, the title changes; otherwise the same prefix appears in the conversation as a status line.

For more copyable prompts, before/after displays, WorkBuddy import steps, and observed outcomes, read the **[examples & real results guide](docs/EXAMPLES.md)**.

Then continue normal work. Examples:

- “Wait for my approval.” → 🔴
- “Continue editing.” → 🧩
- “Mark this task done.” → ✅
- “Use 🚧 instead of 🧩 for active work.” → custom icon
- “Renumber the managed tasks in this project from 01.” → bulk renumbering, if the host can list and rename those tasks

For consistent activation in new conversations, add the following sentence to your host's persistent instructions or always-applied rule:

> Apply the installed agent-traffic-light skill at the start of each task and at lifecycle boundaries, alongside task-specific skills.

Installing a skill does not make it an always-running plugin. Each host decides when to load skills. No installer in this repository rewrites your global rules or other skills.

## Real screenshots and observed results

The repository is public and v1.0.0 has a downloadable skill ZIP. These are actual GitHub page captures from 2026-12-10. The status cards above are illustrations; client behavior is documented separately in the [worked examples](docs/EXAMPLES.md#observed-use-cases).

<details>
<summary>View the public repository and published download screenshots</summary>

**Public source repository** — the `Public` badge is visible.

![Actual GitHub screenshot showing the repository's Public badge and source files](docs/images/github-public.jpg)

**Published release** — v1.0.0, the import ZIP, and its checksum file.

![Actual GitHub release screenshot showing the skill ZIP and checksum download](docs/images/github-release.jpg)

[Image sources and capture notes](docs/images/README.md)

</details>

## Compatibility

| Host | Standard skill installation | Status display |
| --- | --- | --- |
| Codex | Skills CLI or host skills directory | Native task title when a title tool is exposed; otherwise a status line |
| Antigravity | Skills CLI; `.agents/skills/` or `~/.gemini/config/skills/` | Native title only if the session exposes a rename tool; otherwise a status line |
| Cursor | Skills CLI or documented Skills installation | Available title tool, otherwise a status line |
| WorkBuddy | Local skill package import | Available title tool, otherwise a status line |
| CodeBuddy | Skills import or `.codebuddy/skills/` | Available title tool, otherwise a status line |
| Other Agent Skills hosts | Import/copy the same skill folder | Available title command/tool, otherwise a status line |

**Portable instructions do not create a universal sidebar API.** The skill never edits chat databases or installs UI patches. Where task lists are unavailable, numbering is local to the conversation; there is no claim of cross-device or cross-agent global uniqueness.

The package format and installation paths are checked against the sources below. That is not an end-to-end test in every listed client. See [validation cases](docs/VALIDATION.md) for behavior to check in your host.

## Repository layout

```text
skills/agent-traffic-light/
  SKILL.md                 # The portable skill
  references/platforms.md  # Read only for host-specific guidance
docs/                      # Worked examples, images, validation, and publishing notes
```

This is a generalization of the author's locally used `codex-traffic-light` convention. It preserves the four states and stable numbered prefixes while separating host capabilities from lifecycle behavior. The legacy local installation is not modified by this repository.

## Distribution and contribution

The public GitHub repository is the source of truth. The Skills CLI installs directly from it. [skills.sh tracks skills through installation telemetry](https://skills.sh/docs/faq); publishing a repository is not proof of an accepted catalog submission. Other curated lists have their own review criteria. See [publishing notes](docs/PUBLISHING.md).

Report host-specific behavior with the client/version, available title tool (if any), expected result, and observed result. Do not include chat contents, tokens, or private database dumps. Keep platform adapters optional and use supported interfaces.

## Sources

- [Agent Skills specification](https://agentskills.io/specification)
- [Skills CLI and supported agents](https://github.com/vercel-labs/skills)
- [Antigravity skills](https://antigravity.google/docs/skills/)
- [Cursor skills](https://cursor.com/docs/context/skills)
- [WorkBuddy Skills import](https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills)
- [CodeBuddy Skills](https://www.codebuddy.ai/docs/ide/Features/Skills)
- [Codex skills](https://developers.openai.com/codex/skills)
