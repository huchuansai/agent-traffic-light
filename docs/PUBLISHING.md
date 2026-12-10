# Publishing and discovery

## GitHub release

The canonical repository is `huchuansai/agent-traffic-light`. Publish the standard skill under `skills/agent-traffic-light/`. Keep the skill metadata version and Git tag aligned.

For v1.0.0, distribute an import ZIP containing only:

```text
agent-traffic-light/
  LICENSE
  SKILL.md
  references/platforms.md
```

Create the ZIP from the committed skill directory, attach it to the GitHub Release, and attach its SHA-256 checksum. The source repository also includes bilingual installation instructions and acceptance scenarios.

The maintainer's packaging script requires Python 3.8+ and Git; these are not skill runtime dependencies:

```sh
python3 scripts/package_release.py --tag v1.0.0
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
