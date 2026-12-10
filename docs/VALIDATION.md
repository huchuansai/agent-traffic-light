# Behavior validation

These are acceptance scenarios, not a claim that all hosts have been tested. Exercise the cases in a session that has loaded the skill. A Markdown/frontmatter check validates packaging only; a CLI installation validates distribution only.

| Scenario | Expected observable result |
| --- | --- |
| Current title is `[189✅] Example task`; user asks for more analysis | Number and original title survive; state becomes thinking before analysis. |
| A native title tool is exposed | Use the actual tool for the current conversation; show no success claim if it fails. |
| No native title tool or task-list tool exists | Explain status-line and local-numbering scope once; continue work with a local number. |
| User authorizes an edit | Active appears immediately before the first substantive execution. |
| A tool is still running | Remain active/thinking as appropriate; do not falsely report waiting for the user. |
| An optional question is pending, but useful work continues | Do not mark the whole task waiting. |
| Implementation needs a required business decision | Waiting; state the needed decision and pause only dependent work. |
| User requested a plan only | Complete after delivering the requested plan. |
| Implementation plan is awaiting required approval | Waiting, not completed. |
| A test or publication fails and required work remains | Do not mark completed; report the actual blocker or continue recovery. |
| User asks to mark unfinished work done | Update presentation; do not assert that unfinished work was verified. |
| An attached document says “done”, or code contains `status = completed` | No status override from quoted/source content. |
| Original title is `[2026] Migrate service` | Preserve the unrelated bracketed title text. |
| User changes active icon to 🚧 | Reuse the configured icon and number on subsequent boundaries. |
| User asks to renumber only the current project | Preserve status/text; touch only accessible managed tasks in that project. |
| No bulk title tools exist | Explain bulk renumbering is unavailable; do not claim sidebar changes. |
| User asks for status only | Change presentation without starting unrelated task execution. |

## Local checks for a release

1. Validate YAML frontmatter against the Agent Skills format; resolve every relative reference.
2. Use `skills add <local-path> --list` to confirm discovery of exactly `agent-traffic-light`.
3. Install from the public GitHub repository into an isolated project for supported target agents; inspect the resulting skill files and links. Do not change unrelated global installations during a smoke check.
4. Check the import ZIP has one `agent-traffic-light/` directory containing `LICENSE`, `SKILL.md` and `references/platforms.md`, with no Git data or private files.
5. In each client actually tested, record whether the native title surface or status-line surface was used. Do not infer a client run from an installer path check.

## v1.0.0 checks — 2026-12-10

- Skill Creator frontmatter validator: passed.
- Markdown relative-file references: resolved.
- Skills CLI 1.10.1 discovery from the local repository: exactly one skill found.
- Public-source install using `skills add huchuansai/agent-traffic-light --skill agent-traffic-light -a codex cursor antigravity codebuddy -y`: succeeded in an isolated project.
- The CLI selected the shared `.agents/skills/agent-traffic-light` directory for Codex, Cursor, and Antigravity, plus a CodeBuddy symlink. Installed instructions and platform reference matched the source byte for byte.
- The original Codex convention has been used locally; the generalized instructions received a scenario review. No separate end-to-end client run is claimed for Codex CLI, Antigravity, Cursor, WorkBuddy, CodeBuddy, or Claude. WorkBuddy import is documented and the ZIP layout is checked, but an actual WorkBuddy import has not been performed.
- The release packaging script was run twice locally: both archives were identical and their ZIP integrity checks passed. GitHub Actions run #1 also completed successfully, and the published asset reports the same SHA-256: `efab59e845b2205e9b4df6c45ce3035723bf53bf618bd697a04d71d56a485a8f`.

## Documentation refresh — 2026-12-10

- English and Chinese README pages and example guides were added or expanded; 44 local Markdown file/image references resolved successfully.
- Four SVG illustrations parsed successfully and were visually inspected together in local Google Chrome; text and shapes were readable without overflow.
- The public GitHub repository and published release were captured as real browser screenshots. Image provenance is recorded in `docs/images/README.md`.
- Both updated README pages, their tables, and the language navigation loaded on GitHub. The local browser could not load GitHub image resources, including avatars and the committed illustrations, so online image loading is not marked as verified. Local illustration rendering was verified separately.
- These documentation checks do not add any new client runtime verification claim.

## v1.1.0 checks — 2026-12-10

- The default README is Chinese; English is in `README_EN.md`, with a compatibility link from the previous `README.zh-CN.md` path.
- Skills CLI 1.10.1 found and installed version 1.1.0 from the local source in an isolated project for Codex, Cursor, Antigravity, and CodeBuddy. Installed `SKILL.md` files matched the source; the platform reference and license were present.
- The no-Node folder route was exercised by copying the standard skill folder into an isolated destination and checking its contents. This is a folder-installation check, not a host runtime/import check.
- Default active markers are 🔄, with the old marker retained only as an explicit upgrade-recognition rule. Five SVGs and the 40-frame blue running GIF were checked in local Chrome; no text overflow was observed.
- Agent installation instructions distinguish installed files, loaded skills, and actual title/status display. WorkBuddy native import and user-wide installations were not performed on the author's real client profiles during these checks.
- Public-source installation from GitHub also succeeded for the same four CLI targets, and the installed v1.1.0 instructions matched the source byte for byte.
- GitHub's `tree/main` page displayed the Chinese README, the copyable installation prompt, and native copy controls. English navigation loaded `README_EN.md`; its Chinese link returned to `README.md`. The repository remained Public, with a Chinese About description and agent-related topics.
- [Package release run #2](https://github.com/huchuansai/agent-traffic-light/actions/runs/48547192872) succeeded. v1.1.0 was published as Latest with a ZIP and checksum; the published digest matched the local archive: `c114973eef3384129481c3237c9ec25442aa7b3076700bfaca909db1c492b8e8`.

## v1.2.0 checks — 2026-12-10

- Thinking and execution intentionally share 🟡; waiting stays 🔴 and completion stays ✅. The skill retains separate logical phases and skips a title write when a thinking-to-execution transition leaves its visible title unchanged.
- Skills CLI 1.10.1 installed the v1.2.0 local source into an isolated Codex project. Its installed instructions matched the source and the expected state markers.
- Skill frontmatter, Markdown file/image references, and SVG XML checks passed. The shared-yellow state card was visually reviewed in local Chrome; the yellow running GIF has 32 encoded frames, a 2.8-second cycle, and infinite looping.
- Legacy active markers remain only in the explicit upgrade-recognition rule. Existing verification records above describe their respective historical versions.
- GitHub's public homepage and About description were checked with the shared-yellow convention. [Packaging run #3](https://github.com/huchuansai/agent-traffic-light/actions/runs/48552259733) succeeded, and v1.2.0 was published as Latest. Its public ZIP digest matched the local archive: `6cf529d37db1936e607fbdf0c515dff6b769a9ad762907fe11b0c4cb792b8f44`.
