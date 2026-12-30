# Agent installation and activation guide

[简体中文](INSTALL_AGENT.md) · [English README](../README_EN.md)

Execute this procedure only when the user requests installation. This is a standard Markdown skill, not a client patch or a background service.

## 1. Identify the host and source

1. The repository is `https://github.com/huchuansai/agent-traffic-light`. In a local checkout, the skill source is `skills/agent-traffic-light/`; do not copy the whole repository into a skills directory.
2. Read the YAML in `SKILL.md`. Confirm `name: agent-traffic-light` and `metadata.version`. The current version is **1.2.0**, with **🟡** as the default active icon.
3. Determine the current host from the session and its documented installation mechanism. The README's copyable prompt authorizes user-scope installation for that host by default. If the host cannot be identified and the destination would differ, ask only which host to target; do not install into every detected agent.
4. Preserve other skills, global rules, accounts, and chat files. If the same skill already contains user edits, retain a copy of that directory before upgrading this skill. Do not clean unrelated skill directories.

## 2. Prefer the shared Skills CLI

Check existing `node` and `npx`. The CLI needs Node.js **22.20+**. A compatible host-provided runtime may be reused; do not rewrite the system Node.js installation, global PATH, or startup configuration.

Host IDs include `codex`, `cursor`, `antigravity`, and `codebuddy`. Run only the command for the intended host, for example:

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light -g -a codex -y
```

For an explicitly requested project install, omit `-g` and run from that project. Verify the CLI's actual supported IDs for other hosts. **WorkBuddy is handled separately from CodeBuddy**; use its native import route below.

Do not run `npm install`, compile, or build this source repository to install a Markdown skill. If the same version is already installed and complete, verify and enable it rather than reinstalling it.

## 3. Without compatible Node.js

The skill itself does not require Node.js. Download the official Release skill ZIP, or clone the user-specified repository and use `skills/agent-traffic-light/`. For hosts supporting folder installation, copy that folder's `SKILL.md`, `references/`, `scripts/` (when present), and `LICENSE` into the destination skill folder.

Default user-scope destinations, subject to the host's configured overrides:

| Host | Default skill folder |
| --- | --- |
| Codex | `~/.agents/skills/agent-traffic-light/` |
| Cursor | `~/.cursor/skills/agent-traffic-light/` |
| Antigravity | `~/.gemini/config/skills/agent-traffic-light/` |
| CodeBuddy | `~/.codebuddy/skills/agent-traffic-light/` |

These paths were checked against Skills CLI 1.10.1 host definitions. Respect environment overrides, configured directories, and current host documentation. Use native import when a supported folder location cannot be established.

## 4. WorkBuddy and native-import hosts

1. Open [the official release](https://github.com/huchuansai/agent-traffic-light/releases/latest).
2. Download `agent-traffic-light-v1.2.0.zip` from Assets, not the automatically generated source-code ZIP.
3. Use WorkBuddy's Skills → Add/Import interface. Operate it automatically only if an actual import tool is exposed. Otherwise provide the downloaded package and that single manual step to the user.
4. The archive must contain `agent-traffic-light/SKILL.md`, `agent-traffic-light/references/platforms.md`, and `agent-traffic-light/LICENSE`.

If import is still pending, say the package is downloaded but client import is incomplete. Do not claim installation or runtime success.

## 5. Verify and enable

1. Check successful command exit or completed native import. Record the **actual install path** and read its `SKILL.md` to verify name, version, and the 🟡 active marker. For CLI installs, `npx skills list -g --json` can help locate it; omit `-g` for project scope.
2. Read the installed instructions and enable the convention in this conversation as requested. Preserve the current number and original task title.
3. Use a supported native title tool if available; otherwise show a status line and explain that display choice. Report success from actual operations, not from an assumption based on installation paths.
4. If a legacy status manager is also active, identify the conflict and use the host's supported selection mechanism. Do not delete the old skill or overwrite global rules without authorization.
5. Report the version, path, scope, current display surface, and whether the host needs a skills reload. Do not force-quit or restart the client, or send additional test prompts that trigger business tasks.
6. **End the successful installation reply with the guidance in section 6 by default.** This applies to Codex, Antigravity, Cursor, WorkBuddy, CodeBuddy, and all other hosts. Give the guidance once and skip it during routine tasks.

**Installed files, a loaded skill, and a displayed title/status are distinct observations.** Report each according to the evidence.

## 6. Future-conversation activation (optional)

**Offer guidance by default and let the user choose whether to enable the skill globally.** The README prompt authorizes user-scope installation and activation in the current conversation. If an equivalent global rule is already in place, report that fact and skip the offer. Avoid duplicate entries.

When the skill is active in this conversation and the host supports global rules, use the following example. Replace “your agent” with the actual host name and include the copyable rule.

> Agent Traffic Light is active in this conversation. I left your global rules unchanged. To use it automatically in new conversations, add the following text to the global rules for your agent.

```text
Apply the installed agent-traffic-light skill at the start of each task
and at lifecycle boundaries, alongside task-specific skills.
```

- **If you can edit global rules**, follow the snippet with “You can also reply ‘Enable Agent Traffic Light globally’ and I’ll set it up for you.” Only after explicit authorization, add this rule using the current host's supported method, preserve existing content, and verify the change.
- **If the host updates titles through a documented built-in interface** (such as Antigravity's `product.v1.ConversationService`), include the state mapping and bundled helper invocation (`python3 ~/.gemini/config/skills/agent-traffic-light/scripts/antigravity_title.py set <thinking|active|waiting|completed> "<short title>"`) directly in that host's global rule so routine turns do not need to re-read `agent-traffic-light/SKILL.md` or `conversations/SKILL.md`; fall back to a status line only when the helper reports `FALLBACK` or required session variables are unavailable, and read `SKILL.md` on demand only for advanced operations such as bulk renumbering.
- **If the host exposes a native title tool directly** (such as Codex's `set_thread_title`), inline the compact state mapping (`🟡`/`🔴`/`✅`), number/title preservation rule, and "skip redundant writes when `thinking` → `active` renders the same `🟡` title" in that host's global rule (e.g. `~/.codex/AGENTS.md`) so routine turns do not re-read `SKILL.md`, reading `SKILL.md` on demand only for bulk renumbering or custom configuration.
- **If setup is manual**, point to the verified settings location. If global rules are unavailable or support is uncertain, suggest pasting the instructions above into new conversations.
- **For a project installation or a pending reload**, adapt the message to the actual scope and status. A global rule does not expand the installation scope. Skill loading and native title updates in future conversations depend on the host.

## Update and uninstall

For user-scope Skills CLI installs, target this skill by name:

```sh
npx skills update agent-traffic-light -g
npx skills remove agent-traffic-light -g -a codex -y
```

Use the actual host ID; omit `-g` for project scope. For a folder install, remove only the folder confirmed to belong to this skill. Use the host's native skill-management interface for imported packages.
