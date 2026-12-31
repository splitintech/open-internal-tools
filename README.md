<p align="center">
  <img src="docs/brand/splitin-logo.png" alt="SplitIn logo" width="96" height="96">
</p>

# Open Internal Tools

The catalog for SplitIn's independently maintained open-source tools. **All 14 products
have moved to their own repositories.** Product source, tests, issues and releases belong
in those repositories; this hub maintains the directory, program guidance and migration records.

**Find the right project, open its guide and work in the repository that owns it.**

![Rendered catalogue with projects, project names, runtimes and documentation links](docs/screenshots/overview.png)

*An earlier browser view of the catalog. The directory itself requires no installation.*

[Browse projects](#projects) · [Run a project](#getting-started) · [Trace a migration](#migration-and-history) · [Contribute](#contributing)

## Start with a task

| I want to… | Start here |
| --- | --- |
| Share a link at an event or let reviewers open an internal app | [AirDrop QR](https://github.com/splitintech/airdrop-qr) for a scannable card or [My Circle](https://github.com/splitintech/my-circle) for restricted access |
| Build a two-person handoff or a verification screen | [In-app OTP](https://github.com/splitintech/in-app-otp), [Chan Ka Kui](https://github.com/splitintech/chan-ka-kui) or [Dev Tools Client](https://github.com/splitintech/dev-tools-client) |
| Route a project between Slack and an editor | [Slack Agent HQ](https://github.com/splitintech/slack-agent-hq), [Revolver](https://github.com/splitintech/revolver) and [Agent Router](https://github.com/splitintech/vscode-agent-router) |
| Rehearse a payment or plan a campaign | [Mark Baum](https://github.com/splitintech/mark-baum) for synthetic payments or [Carl-Allen](https://github.com/splitintech/carl-allen) for publishing |

Open a product’s README for screenshots and setup. File product issues in the linked repository. Use this hub to report a missing or incorrect catalog entry.

## Projects

The distribution column lists the documented installation channel for each current
candidate. Read the product's guide for the exact version, prerequisites and release
evidence. The product maintainer listed in each row can be reached in that repository.

| Product / repository | Install channel | Runtime | What it does | Current limitations | Maintainer | Documentation |
| --- | --- | --- | --- | --- | --- | --- |
| [AirDrop QR](https://github.com/splitintech/airdrop-qr) | Source-built CLI and library tarball | Node.js 20+ | Generate offline HTML QR cards for AirDrop sharing. | Physical AirDrop transfer and camera scans need device acceptance. | Package maintainer | [README](https://github.com/splitintech/airdrop-qr/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/airdrop-qr/blob/HEAD/docs/repository-release.md) |
| [In-app OTP](https://github.com/splitintech/in-app-otp) | Source-built tarball | Node.js 22 or 24 | Framework-neutral OTP handoff and verification adapters. | The host owns its verification service and live provider setup. | Package maintainer | [README](https://github.com/splitintech/in-app-otp/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/in-app-otp/blob/HEAD/docs/repository-release.md) |
| [Contact Converter](https://github.com/splitintech/rtf-to-vcard) | Browser converter or source CLI | Modern browser / Python 3.9+ | Convert TXT, CSV, HTML and RTF contacts into vCard exports. | Browser uploads are limited to UTF-8 files up to 5 MB and 20,000 contacts. RTF uses the CLI. | Converter maintainer | [README](https://github.com/splitintech/rtf-to-vcard/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/rtf-to-vcard/blob/HEAD/docs/plans/2026-12-30-functional-readiness-implementation.md) |
| [Mac Unlock Notify](https://github.com/splitintech/mac-unlock-notify) | Source checkout and install.sh | macOS / zsh / Python 3 | Send a Slack notification when a Mac is unlocked. | Slack alerts need a webhook and a graphical Mac session. Physical unlock acceptance is pending. | Utility maintainer | [README](https://github.com/splitintech/mac-unlock-notify/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/mac-unlock-notify/blob/HEAD/docs/plans/2026-12-30-functional-readiness-implementation.md) |
| [Chan Ka Kui](https://github.com/splitintech/chan-ka-kui) | Source-built SDK and service tarballs | Node.js 20+ / PostgreSQL 15 or 16 | Provider contracts, verification engine, server, CLI and adapters. | The beta is qualified with synthetic providers. Each real verification profile needs its own approval. | SDK maintainer | [README](https://github.com/splitintech/chan-ka-kui/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/chan-ka-kui/blob/HEAD/docs/quickstart-walkthrough.md) |
| [Dev Tools Client](https://github.com/splitintech/dev-tools-client) | Source-built browser client tarball | TypeScript / React 18 or 19 | Browser-facing verification tools with bundled dependencies. | The host supplies the verification service and authentication. | Browser SDK maintainer | [README](https://github.com/splitintech/dev-tools-client/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/dev-tools-client/blob/HEAD/docs/plans/2026-12-30-functional-readiness-implementation.md) |
| [Slack Agent HQ](https://github.com/splitintech/slack-agent-hq) | Self-host from source | Node.js 22.13+ | Route project threads and agent requests through Slack. | Live Slack and agent-provider operation need separate acceptance. | Router maintainer | [README](https://github.com/splitintech/slack-agent-hq/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/slack-agent-hq/blob/HEAD/docs/plans/2026-12-30-functional-readiness-implementation.md) |
| [Revolver](https://github.com/splitintech/revolver) | Self-host from source | Node.js 22.13+ | Coordinate planning, implementation and review in Slack threads. | Live Slack thread handoffs need a test workspace and configured agents. | Workflow maintainer | [README](https://github.com/splitintech/revolver/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/revolver/blob/HEAD/docs/plans/2026-12-30-functional-readiness-implementation.md) |
| [Agent Router](https://github.com/splitintech/vscode-agent-router) | Source-built VSIX | VS Code / Cursor / Node.js 20+ | Dispatch work through MCP, CLI and API integrations. | Editor compatibility, peer access and marketplace release status depend on the exact build. | Extension maintainer | [README](https://github.com/splitintech/vscode-agent-router/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/vscode-agent-router/blob/HEAD/docs/repository-release.md) |
| [My Circle](https://github.com/splitintech/my-circle) | Source checkout or source-built gateway tarball | Node.js 20+ | Restrict shared app links by invite list, network and expiry. | Production use requires an email delivery adapter and shared persistence. | Gateway maintainer | [README](https://github.com/splitintech/my-circle/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/my-circle/blob/HEAD/docs/repository-release.md) |
| [Mark Baum](https://github.com/splitintech/mark-baum) | Source-built synthetic beta tarball | Node.js 22+ / React | Orchestrate payment journeys; not a production banking integration. | Supports synthetic practice and a manual handoff. Live bank initiation and reporting are unavailable. | Payment workflow maintainer | [README](https://github.com/splitintech/mark-baum/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/mark-baum/blob/HEAD/docs/operations.md) |
| [Neighborhood Map Studio](https://github.com/splitintech/neighborhood-map-studio) | Self-hosted source service or container | Python 3.11 / Node.js 22+ | Edit illustrated OSM neighborhood maps with Leaflet and FastAPI. | Shared workspace access and backups depend on the configured deployment. | Map Studio maintainer | [README](https://github.com/splitintech/neighborhood-map-studio/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/neighborhood-map-studio/blob/HEAD/docs/operations.md) |
| [Carl-Allen](https://github.com/splitintech/carl-allen) | Source-built CLI, SDK and MCP workspace | Node.js 22.13+ | Durable outreach orchestration with CLI, HTTP, MCP and Papr clients. | Packages use development versions. Each live publishing channel needs operator acceptance. | Publishing workflow maintainer | [README](https://github.com/splitintech/carl-allen/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/carl-allen/blob/HEAD/docs/release.md) |
| [Moggridge](https://github.com/splitintech/moggridge) | Source-built React and React Native beta tarball | React / React Native / Node.js 22 or 24 | Cross-platform motion, gestures and interaction primitives. | Public npm 0.1.0 is the legacy API. Physical devices and beta publication remain separate gates. | Motion library maintainer | [README](https://github.com/splitintech/moggridge/blob/HEAD/README.md) · [Guide](https://github.com/splitintech/moggridge/blob/HEAD/docs/release.md) |

## Getting started

Clone the selected product repository and follow its README. For example:

```sh
git clone https://github.com/splitintech/airdrop-qr.git
cd airdrop-qr
npm ci
npm test
npm run build
```

See the product’s guide for its supported install channel and operating requirements.

## Migration and history

The former product directories have been removed from `main`. Their source history,
tags and releases remain in Git. Old folder URLs targeting `main` no longer resolve;
use the canonical repositories above or the immutable links in the
[migration index](docs/migrations/README.md).

- [First nine migrations](docs/migrations/2026-10-29.json)
- [Four previously branch-only products](docs/migrations/2026-10-29-remaining.json)
- [Moggridge provenance](https://github.com/splitintech/moggridge/blob/main/docs/migration.md)

Migration ledgers describe the source and destination snapshots at the time of each move.
Historical branches remain available for reference. New work and releases belong in the
standalone repositories. This hub has no product build or publishing workflow.

## Branch protection

The [migration-time protection record](docs/repository-protection.md) lists the rules and required checks verified during migration. Check the product repository’s GitHub settings for current rules.

## Contributing

For a product change or bug report, use its canonical repository. For directory, program
or migration-documentation changes, open a pull request here and run:

```sh
python3 scripts/check-catalog.py
python3 scripts/check-public-links.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md). The [program guide](docs/program.md) preserves
our engineering mission, contributor model and open-source product philosophy.

## SplitIn

- [Engineering and the wider tech stack](https://www.splitin.net/tech-stack)
- [Open Internal Tools on SplitIn](https://www.splitin.net/engineering/open-internal-tools/open-internal-tools)
- [Careers and project maintainers](https://www.splitin.net/careers-requests)

## License

This catalog is MIT-licensed; see [LICENSE](LICENSE). Consult each product repository
for its license and dependency notices.
