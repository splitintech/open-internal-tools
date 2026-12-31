# Contributing to open internal tools

This repository is the catalog for independently maintained Open Internal Tools products. Product pull requests belong in their canonical repositories.

## Who we want

**Domain specialists** and **tool specialists** who maintain that domain or tool end to end. You pick the **right language and OSS for the job**, keep **indie-developer cost**, **can write without AI**, and **delegate to LLMs and multi-agent workflows** to solve more problems and ship faster. Build internally → open-source package → versioned out-of-the-box apps. Work **synchronously with other contributors and agents**. A package may stay MIT and later also become a hosted SplitIn product.

See the [project catalog](README.md#projects) for each product’s runtime and canonical documentation. This catalog does not need product dependencies.

## How to work

1. Select the canonical repository from the [project catalog](README.md#projects).
2. Follow that repository's README and contributor instructions. Product code, tests, issues and releases belong there.
3. Submit hub pull requests for catalog, program guidance and historical migration records.
4. Coordinate with the product maintainer and keep credentials and local configuration out of Git.

## Releases

The destination repository owns its releases. Use the channel and guide listed in the
[project catalog](README.md#projects). Before enabling a registry or marketplace release,
verify the exact version in that channel and install it in a clean consumer. Each
product's release record owns its runtime, provider and device qualification.

Historical hub tags and releases remain available. Do not publish the same product from both repositories. The [migration ledger](docs/migrations/2026-10-29.json) records pinned source and destination revisions. The [migration index](docs/migrations/README.md) also covers the four former branch-only projects and Moggridge.

## Catalog checks

A product maintainer changing the repository name, install channel or availability
opens a hub issue or pull request with the product's release or acceptance evidence.
The catalog maintainer updates `docs/catalog.json` and the README together. For a
rename, update the current repository in the migration index and retain the recorded
source, destination and migration commit.

Run the offline catalog check and its regression tests before opening the pull request.

```sh
python3 scripts/check-catalog.py
python3 -B -m unittest discover -s scripts -v
```

Run the signed-out checks with `python3 scripts/check-public-links.py`. Open the product
README and guide to review the documented install channel and current limitations.
The catalog workflow reports offline integrity and public navigation as separate jobs.
Product checks and release approvals stay in the owning repository. The checked-in
protection records document the migration-time rules.

## Maintainers

Each **domain specialist** or **tool specialist** owns everything for that tool or domain: scope, architecture, docs, versions, out-of-the-box apps, and supporting internals. They are the SplitIn tech-career CTO for that project. They ship in sync with other specialists and agents.

## Careers

SplitIn tech careers: [https://www.splitin.net/careers-requests](https://www.splitin.net/careers-requests)
