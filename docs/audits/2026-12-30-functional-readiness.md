# open-internal-tools functional readiness audit

30 December 2026 · Reviewed `main` at [a28ba46c49](https://github.com/splitintech/open-internal-tools/commit/a28ba46c493d2d46f98e4c9fb3d15ad2efc8a8c2).

**The migration catalog passed its validator. It is usable as a directory.**

The hub is a GitHub document and machine-readable inventory of 14 migrated projects. Product code, releases and operational backends live with the individual repositories.

## User workflows and backend coverage

| Workflow | Evidence at this revision | Remaining boundary |
| --- | --- | --- |
| Find the owner | The catalog maps old product names and paths to destination repositories. The local validator passed on the full catalog assets. | When a repository is renamed, check the destination URL and migration record together. |
| Assess a product | The directory links to product-specific builds, tests and release instructions. Its own historical release belongs to an earlier migration stage. | The hub has no runtime to exercise. Its green check cannot establish product behavior or provider availability. |

## Verification record

| Check | Entry point | Observed result |
| --- | --- | --- |
| catalog | `python3 scripts/check-catalog.py` | Passed |

GitHub reported **success** on the reviewed commit.

- [check](https://github.com/splitintech/open-internal-tools/actions/runs/51585220052/job/159436853081) — success.

## Distribution and hosted evidence

GitHub’s latest release was [verification-adapter-sdk-v0.1.0-beta.0](https://github.com/splitintech/open-internal-tools/releases/tag/verification-adapter-sdk-v0.1.0-beta.0). GitHub listed no separately attached assets.

The [public engineering page](https://www.splitin.net/engineering/open-internal-tools/open-internal-tools) returned HTTP 200 with Vercel’s `react-request-ssr` response header and a heading in the original HTML. This checks the product page. The workflow results above describe the executable itself.

## Acceptance still open

Maintain destination and migration integrity. Use each product's own audit for backend, installation and operational acceptance.

## Reviewed source

- [docs/catalog.json](https://github.com/splitintech/open-internal-tools/blob/a28ba46c493d2d46f98e4c9fb3d15ad2efc8a8c2/docs/catalog.json)
- [docs/migrations/README.md](https://github.com/splitintech/open-internal-tools/blob/a28ba46c493d2d46f98e4c9fb3d15ad2efc8a8c2/docs/migrations/README.md)
- [docs/program.md](https://github.com/splitintech/open-internal-tools/blob/a28ba46c493d2d46f98e4c9fb3d15ad2efc8a8c2/docs/program.md)
- [scripts/check-catalog.py](https://github.com/splitintech/open-internal-tools/blob/a28ba46c493d2d46f98e4c9fb3d15ad2efc8a8c2/scripts/check-catalog.py)
