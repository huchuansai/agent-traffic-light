<div align="center">
  <img src="docs/images/logo.svg" width="80" alt="Agent Traffic Light logo" />
  <h1>Agent Traffic Light</h1>
  <p><strong>Make agent task progress visible at a glance.</strong></p>
  <p>🟡 Thinking · 🟡 Running · 🔴 Waiting · ✅ Completed</p>
  <p><a href="README.md">简体中文</a> | <strong>English</strong></p>
  <p><a href="https://github.com/huchuansai/agent-traffic-light/releases/latest">v1.2.0 Stable</a> · <a href="LICENSE">MIT</a> · Standard Agent Skills · No skill runtime dependencies</p>
  <p><a href="#install-and-enable">Install</a> | <a href="#states-and-visible-effects">States</a> | <a href="#features">Features</a> | <a href="#host-support">Hosts</a> | <a href="docs/EXAMPLES.md">Examples</a></p>
</div>

![Four states: yellow thinking and running, red waiting, and a green completion check](docs/images/states-en.svg)

A **public, open-source, portable task-status skill** for Codex, Antigravity, Cursor, WorkBuddy, and other hosts that can load standard `SKILL.md` packages. Use a native title tool when exposed; otherwise show a status line in the conversation.

## Install and enable

### Option 1: copy this whole prompt to your agent

**Copy the complete block below and send it to the agent you use.** It covers installation, verification, and activation for the current conversation:

```text
Please install and enable Agent Traffic Light:
https://github.com/huchuansai/agent-traffic-light

Read README_EN.md and docs/INSTALL_AGENT_EN.md first.
Identify the agent I am currently using. Prefer an existing compatible
Node.js runtime and the Skills CLI. Install only agent-traffic-light
for this host, using user scope by default.
If no compatible runtime exists, follow the guide's standard skill-folder
or official Release-package route; do not force a system Node.js upgrade
just to install a Markdown skill.
Preserve other skills, account settings, chat history, global rules,
and existing task numbers. Do not force-quit or restart the client.
Verify the skill name, version, and actual install path, read SKILL.md,
and enable it in this conversation. Tell me whether it uses a native
title or a conversation status line.
If importing requires a manual step, explain only that necessary step
and do not claim installation has already succeeded.
```

See the **[Agent installation guide](docs/INSTALL_AGENT_EN.md)** for a local checkout, CLI installation, installation without Node.js, and WorkBuddy import.

### Option 2: run the command yourself

With Node.js **22.20+**, use the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

Choose the host and scope in the installer. This example installs for Codex at user scope; use `cursor`, `antigravity`, or `codebuddy` for the corresponding host:

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -g -a codex -y
```

Without `-g`, project scope is the default. The skill itself is Markdown and needs no Node.js, Python, plugin, account, or network connection at runtime.

### Option 3: import the skill ZIP

Download **`agent-traffic-light-v1.2.0.zip`** from the Assets section of [Releases](https://github.com/huchuansai/agent-traffic-light/releases/latest). Import it through the client's Skills interface. WorkBuddy supports a Skills → Add/Import workflow; exact menu labels vary by version.

Choose the named **skill package**, not GitHub's automatic source-code ZIP. It contains `SKILL.md`, the host reference, and the MIT license.

### After installation, send this to start

```text
Enable agent-traffic-light in this conversation. Keep the existing number
and task title, and use 🟡 thinking, 🟡 running, 🔴 waiting, and ✅ completed
as the task actually progresses.
```

For future conversations, you can add this to the host's persistent instructions or always-applied rule:

```text
Apply the installed agent-traffic-light skill at the start of each task
and at lifecycle boundaries, alongside task-specific skills.
```

## States and visible effects

| Symbol | Shape and color | State | Use when |
| --- | --- | --- | --- |
| 🟡 | Yellow circle | Thinking `thinking` | Reading, understanding, investigating, or planning. |
| 🟡 | Yellow circle | Running `active` | Starting authorized edits or substantive actions. |
| 🔴 | Red circle | Waiting `waiting` | Paused for required input, approval, an explicit pause, or an unblock. |
| ✅ | Green check box | Completed `completed` | The requested result is delivered and appropriately checked, or the user explicitly marks it done. |

Explanatory status labels:

```text
[42🟡] Thinking...
[42🟡] Running...
[42🔴] Waiting...
[42✅] Completed
```

Real tasks keep their original title, such as `[42🟡] Project documentation update`; `42` is an example. **Thinking and running share yellow; a green check marks completion.** Thinking-to-running transitions keep the same title marker; normal progress messages explain the phase. Emoji glyphs vary by host font.

<table>
  <tr>
    <td width="50%"><img src="docs/images/active-running.gif" alt="Illustrated pulsing yellow running indicator" /><p><strong>Running animation</strong>: a documentation illustration. The title's 🟡 is a static character and needs no rapid background renaming.</p></td>
    <td width="50%"><img src="docs/images/lifecycle-en.svg" alt="Thinking, running, optional waiting, and completion lifecycle" /><p><strong>Follow actual progress</strong>: waiting is optional; execution resumes after the required input arrives.</p></td>
  </tr>
</table>

## Features

- **Four states** distinguish understanding, execution, waiting, and delivery.
- **Stable numbering** survives state transitions and follow-ups; users may supply a number.
- **Portable display** uses an available native title tool or a conversation status line.
- **User controls** support explicit pause, resume, mark-done, and custom icons.
- **Scoped renumbering** works on the requested managed tasks when listing and rename tools exist.
- **Lightweight installation** uses the same instructions through a skill folder, the Skills CLI, or an import ZIP.

## Three tasks to try

| Send this to your agent | Expected behavior |
| --- | --- |
| “Analyze the material I provide and give a conclusion without editing files.” | 🟡 analyze → ✅ deliver the conclusion. |
| “Give an implementation plan, then wait for my confirmation before editing.” | 🟡 plan → 🔴 wait; after confirmation, 🟡 execute → ✅ deliver. |
| “Turn my meeting notes into an action list and save it to the specified file.” | 🟡 understand → 🟡 organize and save → ✅ deliver the file. |

For copyable prompts, before/after effects, and observed operations, see **[Examples and real results](docs/EXAMPLES.md)**.

## Host support

| Host | Recommended installation | Visible effect |
| --- | --- | --- |
| Codex | Skills CLI or a standard skills directory | Native task title when exposed, otherwise a status line. |
| Antigravity | Skills CLI, `.agents/skills`, or `~/.gemini/config/skills` | Use the current session's title capability, otherwise a status line. |
| Cursor | Skills CLI or host Skills interface | Available title tool, otherwise a status line. |
| WorkBuddy | Official Release skill-package import | Available title tool, otherwise a status line. |
| CodeBuddy | Skills CLI, import, or `.codebuddy/skills` | Available title tool, otherwise a status line. |
| Other Agent Skills hosts | Import/copy the same skill folder | The same lifecycle rules using the host's actual display capabilities. |

Installation does not establish native title-tool support. See the actual scope of checks in [VALIDATION.md](docs/VALIDATION.md).

## Update and uninstall

For a user-scope Skills CLI installation:

```sh
npx skills update agent-traffic-light -g
npx skills remove agent-traffic-light -g -a codex -y
```

Use the same host name as the original install; omit `-g` for project scope. Update or remove manually imported skills through the same host's Skills management interface.

v1.2.0 uses 🟡 for both thinking and running, while completion stays ✅. It recognizes active prefixes from v1.0.0 and v1.1.0 while preserving the number and title. Explicit user icon customizations still take precedence.

## FAQ

**Why is no light visible after installation?** Skill discovery is managed by the host. Reload skills or start a new conversation through its supported mechanism, then explicitly enable `agent-traffic-light`.

**Does every sidebar support title changes?** Native renaming requires a tool exposed by the host. Otherwise use a status line; this skill does not edit chat databases.

**Are numbers globally unique across agents and devices?** Numbers use the observable task-list scope. Without a task list, numbering is conversation-local.

**Does a running command mean waiting?** No. Red indicates an actual pause. A failed required check with remaining work is not completion.

## Real screenshots

<details>
<summary>View real public repository and release captures</summary>

![Actual Chinese homepage showing the copy-to-agent installation prompt](docs/images/agent-install-entry.jpg)

![Actual public repository screenshot with Public badge](docs/images/github-public.jpg)

![Actual GitHub Release and downloadable skill package](docs/images/github-release.jpg)

[Image provenance](docs/images/README.md) distinguishes screenshots from illustrations.

</details>

## Documentation and open source

- [中文默认首页](README.md)
- [Agent installation guide](docs/INSTALL_AGENT_EN.md)
- [Examples and real results](docs/EXAMPLES.md)
- [Validation](docs/VALIDATION.md) · [Publishing and indexing](docs/PUBLISHING.md)
- [Skill instructions](skills/agent-traffic-light/SKILL.md) · [MIT License](LICENSE)

The presentation, language switch, and copy-to-agent installation entry were informed by [Agy Powertools](https://github.com/WhiteBr1ck/agy-powertools). The lifecycle rules and illustrations are this project's independent implementation. The format follows the [Agent Skills specification](https://agentskills.io/specification); distribution uses the [Skills CLI](https://github.com/vercel-labs/skills).
