# Host capability guide

The portable contract is the same on every host: lifecycle rules work as instructions; native title changes require an available host capability. Skill discovery paths do not prove title-management support. Check tools exposed in the current session rather than assuming capabilities from a product name.

## Codex

If the Codex desktop session exposes `set_thread_title`, use it for the current thread; a thread-list operation may supply the numbering scope. Some sessions namespace these tools. Discover the actual tool and schema before calling it. Do not require the Codex desktop connector in Codex CLI or in another host. Without a title operation, use a status line.

To cut per-turn overhead on Codex, inline the compact state mapping (`🟡` thinking/active, `🔴` waiting, `✅` completed), preserve-number/title rule, and "skip `set_thread_title` when `thinking` → `active` keeps the same `🟡` title" directly in `~/.codex/AGENTS.md` so routine turns do not re-read `SKILL.md` (read `SKILL.md` on demand only for advanced operations such as bulk renumbering).

## Antigravity

If the session exposes Antigravity's built-in `conversations` interface (`product.v1.ConversationService` via `ANTIGRAVITY_LS_ADDRESS`, `ANTIGRAVITY_CSRF_TOKEN`, and `ANTIGRAVITY_CONVERSATION_ID`), treat it as the documented host interface for reading and updating the current conversation title (`annotations.title`), or use a native conversation-title tool if one is exposed directly.

To avoid re-reading `SKILL.md` and `conversations/SKILL.md` or writing ad-hoc HTTP scripts on every turn, prefer calling the bundled zero-dependency helper script directly:

```sh
# Start/reopen a task (auto-numbers new conversations; preserves existing number & title)
python3 ~/.gemini/config/skills/agent-traffic-light/scripts/antigravity_title.py set thinking "Short title in user language"

# Switch lifecycle states on an existing managed conversation (no ListConversations call needed)
python3 ~/.gemini/config/skills/agent-traffic-light/scripts/antigravity_title.py set waiting
python3 ~/.gemini/config/skills/agent-traffic-light/scripts/antigravity_title.py set completed
```

The helper automatically:
- skips `ListConversations` when the current conversation already has a managed `[NN<icon>]` prefix;
- skips redundant `UpdateConversation` writes when the rendered title is unchanged (e.g. `thinking` → `active`);
- preserves existing managed titles unless `--rename` is passed;
- exits non-zero with `FALLBACK: ...` when session variables are missing or the local service call fails, so the agent can fall back cleanly to a status line.

Merely having Antigravity, an extension, or an `agy` command without that documented interface or required session variables does not establish this capability. If unavailable or if the documented call fails, use a status line. Do not install an extension, enable debugging, inject UI code, or call undocumented internal RPCs just to display this skill's status.

## Cursor

Use a conversation-title tool if one is exposed; otherwise use a status line. A manual rename control in the application does not imply that the agent can operate it. Do not edit Cursor's local conversation storage.

## WorkBuddy / CodeBuddy

Import the standard skill through the client's supported Skills interface, or use a documented skills directory for that client version. The WorkBuddy documentation confirms local package import; CodeBuddy documentation separately describes `.codebuddy/skills`. Do not assume those are identical products with identical paths or title tools. Use a status line unless an actual rename capability is exposed.

## Other Agent Skills hosts

Claude Code, Copilot, OpenCode, and other compliant hosts can read the same instructions. Inspect their current session tools or documented commands. If there is no supported native rename mechanism, use the portable status line. No platform-specific installation or runtime is required for the skill's core behavior.

## Examples

- Native rename succeeds: update `[12🟡] Example task` to `[12✅] Example task`; deliver the result without repeating the same label in chat.
- No rename tool: say once, in the user's language, “This session does not expose title updates; I will show status in the conversation.” Then use `[01🟡] Example task` as the status line.
- Native rename fails: report the failure briefly once and continue with the same number on a status line. Do not claim that the sidebar changed.
