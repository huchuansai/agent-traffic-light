# Agent Traffic Light

[简体中文](README.zh-CN.md) · [Skill instructions](skills/agent-traffic-light/SKILL.md) · MIT

One portable Agent Skill for numbered task titles and visible lifecycle status:

```text
[01🟡] Investigate startup     thinking
[01🧩] Investigate startup     executing
[01🔴] Investigate startup     waiting
[01✅] Investigate startup     completed
```

Keep the same conversation number while its status changes. Customize icons, resume completed tasks, or explicitly renumber a supported task list.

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

Ask your agent:

> Enable agent-traffic-light for this conversation. Keep the same number on follow-ups and update the status as work progresses.

Then continue normal work. Examples:

- “Wait for my approval.” → 🔴
- “Continue editing.” → 🧩
- “Mark this task done.” → ✅
- “Use 🚧 instead of 🧩 for active work.” → custom icon
- “Renumber the managed tasks in this project from 01.” → bulk renumbering, if the host can list and rename those tasks

For consistent activation in new conversations, add the following sentence to your host's persistent instructions or always-applied rule:

> Apply the installed agent-traffic-light skill at the start of each task and at lifecycle boundaries, alongside task-specific skills.

Installing a skill does not make it an always-running plugin. Each host decides when to load skills. No installer in this repository rewrites your global rules or other skills.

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
docs/                      # Validation and publishing notes for maintainers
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
