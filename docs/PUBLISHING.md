# Publishing and discovery

## GitHub release

The canonical repository is `huchuansai/agent-traffic-light`. Publish the standard skill under `skills/agent-traffic-light/`. Keep the skill metadata version and Git tag aligned.

Distribute an import ZIP containing only:

```text
agent-traffic-light/
  LICENSE
  SKILL.md
  references/platforms.md
```

Create the ZIP from the committed skill directory, attach it to the GitHub Release, and attach its SHA-256 checksum. The source repository also includes bilingual installation instructions and acceptance scenarios.

The maintainer's packaging script requires Python 3.8+ and Git; these are not skill runtime dependencies:

```sh
python3 scripts/package_release.py --tag v1.2.0
```

The script reads the tagged Git files and fixes ZIP metadata so repeated builds produce the same bytes in the same Python/zlib environment. To upload without a local GitHub API connection, first create a release draft for that tag, then manually run **Actions → Package release** with the tag. The workflow uploads only the import ZIP and checksum to that existing release. Review the files and publish the draft.

## skills.sh

[The official FAQ](https://skills.sh/docs/faq) says listing is driven by anonymous Skills CLI installation telemetry. There is no separate catalog PR requirement. Confirm the public repository can be discovered and installed using:

```sh
npx skills add huchuansai/agent-traffic-light --skill agent-traffic-light
```

An installation is evidence that distribution works; it is not proof that the directory page or search index is already visible. Report those outcomes separately. Do not manufacture install counts or repeatedly install to inflate rankings.

## Curated lists

Read the current contribution policy before submitting. Use one concise entry pointing to this public repository, state actual tested behavior, and preserve any platform caveats. A submitted pull request is awaiting maintainer review until merged.

- [VoltAgent/awesome-agent-skills contribution policy](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md) requires proven community usage and explicitly excludes newly created skills. Wait until that criterion is met rather than submitting a premature PR.
- Other catalogs can have different maturity, format, or testing requirements. Do not claim acceptance based on creating a fork, draft entry, or pull request.

## Scope

Publishing this package does not migrate existing local installations, alter global rules, or grant any new conversation-management permissions. Users choose installation scope and activation rules in their own host.

## Current release — v1.2.0, 2026-12-10

Thinking and execution share the yellow 🟡 marker. Waiting remains 🔴 and completion remains ✅. Logical phases stay distinct, and unchanged visible titles are not rewritten. The Chinese-first homepage, English documentation, Agent installation guides, artwork, animation, and repository About description use the same convention.

[v1.2.0](https://github.com/huchuansai/agent-traffic-light/releases/tag/v1.2.0) is published as Latest with its skill ZIP and checksum. [Packaging run #3](https://github.com/huchuansai/agent-traffic-light/actions/runs/48552259733) succeeded. The public asset SHA-256 matches the local package: `6cf529d37db1936e607fbdf0c515dff6b769a9ad762907fe11b0c4cb792b8f44`.

## Previous release — v1.1.0, 2026-12-10

The default homepage is Chinese, with English in `README_EN.md`. Both languages include a complete copy-to-agent installation prompt and a dedicated installation guide. The default active marker is blue 🔄, with green reserved for completion.

[v1.1.0](https://github.com/huchuansai/agent-traffic-light/releases/tag/v1.1.0) is published as Latest with the skill ZIP and checksum. [Packaging run #2](https://github.com/huchuansai/agent-traffic-light/actions/runs/48547192872) succeeded; the published SHA-256 is `c114973eef3384129481c3237c9ec25442aa7b3076700bfaca909db1c492b8e8`.

GitHub's Public badge, Chinese homepage, bidirectional language links, installation copy controls, Chinese About description, and agent-related topics were checked through the author's Chrome session. Public-source installation of v1.1.0 was verified separately. No new third-party catalog acceptance is claimed.

## Initial v1.0.0 publication — 2026-12-10

| Channel | Observed result |
| --- | --- |
| GitHub source | Public repository, `main` pushed, `v1.0.0` tag published. |
| GitHub Release | [v1.0.0](https://github.com/huchuansai/agent-traffic-light/releases/tag/v1.0.0) published with import ZIP and checksum. |
| Release packaging | [Package release run #1](https://github.com/huchuansai/agent-traffic-light/actions/runs/48541737902) succeeded; published ZIP digest matches the local build. |
| Skills CLI | Public-source installation succeeded for the four agent targets recorded in `VALIDATION.md`. |
| skills.sh directory | Detail and repository pages returned 404 when checked after installation. Telemetry receipt and indexing are not confirmed. |
| VoltAgent/awesome-agent-skills | No PR submitted: requires community adoption and excludes brand-new skills. |
| heilcheng/awesome-agent-skills | No PR submitted: its [agent instructions](https://github.com/heilcheng/awesome-agent-skills/blob/main/AGENTS.md) require at least 20 stars and prohibit submissions for repositories younger than 14 days. |
| travisvn/awesome-claude-skills | No PR submitted: [guidelines](https://github.com/travisvn/awesome-claude-skills/blob/main/CONTRIBUTING.md) require at least 10 stars and exclude AI-assisted submissions. |
| JackyST0/awesome-agent-skills | No PR submitted: [guidelines](https://github.com/JackyST0/awesome-agent-skills/blob/main/CONTRIBUTING.md) require at least 512 stars. |
| ComposioHQ/awesome-claude-skills | No PR submitted: [guidelines](https://github.com/ComposioHQ/awesome-claude-skills/blob/master/CONTRIBUTING.md) require testing on a Claude surface; this release has not been run there. |

A concise candidate entry for a future eligible link catalog, to be adjusted to its current format:

```markdown
- [huchuansai/agent-traffic-light](https://github.com/huchuansai/agent-traffic-light/tree/main/skills/agent-traffic-light) - Numbered task titles and lifecycle indicators with a portable status-line fallback.
```
