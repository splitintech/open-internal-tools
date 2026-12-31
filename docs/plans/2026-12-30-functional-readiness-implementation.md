# open-internal-tools implementation and acceptance plan

30 December 2026 · Implementation and acceptance record · [Functional readiness audit](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/open-internal-tools/commit/228395b5f99e401053725debcd4c0b5f916d02cd).

**Starting point.** The migration catalog passed its validator. It is usable as a directory.

**Accountable roles.** Catalog maintainer for entries and migrations. Each destination repository owns its release facts.

**Prepare before starting.** Use the machine-readable catalog, migration ledger, current destination repository names and an anonymous browser session.

## Remaining audit items

| Audited workflow | Open work recorded in the audit | Steps |
| --- | --- | --- |
| Find the owner | Catalog, README and migration index reconciled for all 14 projects. | 1, 2, 3, 4 |
| Assess a product | Each entry lists its installation channel, owning maintainer, current limitations and the destination guide. Product qualification stays with that maintainer. | 2, 4 |

## Implementation sequence

### 1. Reconcile the 14 migrated projects

Match every catalog ID to its migration entry, canonical GitHub owner and current destination. Record renamed repositories and links that rely on redirects. Keep the historical source revision intact.

**Acceptance.** Every migrated ID has one authoritative live destination and a traceable historical pointer.

### 2. Validate real navigation

Run the catalog validator and open each README, guide and migration link as a signed-out visitor. Compare displayed install path, project name and maturity with the destination repository’s current release documentation.

**Acceptance.** All public links resolve to the intended project and the directory does not advertise a missing artifact or live backend.

### 3. Correct and guard drift

Update stale display names and current targets in the catalog and README together. Add a focused validator case for each inconsistency found, preserving aliases and immutable migration records where used for provenance.

**Acceptance.** A clean run catches a deliberately stale test destination or duplicate ID, and passes for every real current row.

### 4. Define review ownership

When a product changes name, distribution or availability, have its maintainer flag the catalog entry. Publish the directory change and follow the link through to the product audit or release guide.

**Acceptance.** A signed-out reader can find the owner, install channel and current limitations. Directory CI and the individual product’s own verification remain separately identifiable.

## Implementation evidence

| Step | Result |
| --- | --- |
| 1. Reconcile destinations | All 14 current catalog IDs match their GitHub repository slugs. The migration index retains each former directory, pinned source snapshot and migrated commit. Five former destination URLs redirect to the recorded canonical repository. Moggridge owns the migrated React folder, while the separate legacy React repository retains its independent history. The JSON ledgers and protection snapshot were preserved. [Migration index](../migrations/README.md). |
| 2. Verify signed-out navigation | 85 of 85 public URLs resolved to their expected path. The check covered 14 repository landing pages, 14 READMEs, 14 release or acceptance guides, 14 historical source trees and 14 migrated commits. It also checked five legacy repository URLs and their five commit redirects, both Moggridge history links and three SplitIn links. GitHub's page metadata confirmed the expected repository for every GitHub response. |
| 3. Guard against drift | The offline validator passed on all 14 rows. Six regression cases passed, covering the intact catalog, duplicate IDs, stale repositories and guides, README display name drift, and pinned source changes. |
| 4. Define ownership | Each row gives the owning maintainer and links directly to the repository's README and release or acceptance guide. The contribution guide describes who updates install channels and limitations and where they record release evidence. [Project catalog](../../README.md#projects) · [Contributor workflow](../../CONTRIBUTING.md#catalog-checks). |

The signed-out comparison used each destination README and its readiness or release
documentation. Chan Ka Kui's README still includes a bare npm command even though
its owning acceptance record reports that the exact beta is unavailable in the
registry. The catalog links to its packed-source walkthrough. The Agent Router
entry uses the source VSIX and leaves marketplace availability to the extension owner.
For Moggridge the catalog identifies the beta tarball and distinguishes the older
public registry version. Signed-out HTTP checks qualify these directory links. Each
product owns fresh install, hardware, vendor or deployment acceptance.

## Verification

```sh
python3 scripts/check-catalog.py
python3 -B -m unittest discover -s scripts -v
python3 scripts/check-public-links.py --receipts /tmp/catalog-navigation.json
```

The `Catalog integrity` workflow runs the offline validator and regressions in
`check`. The separate `public-navigation` job runs on pull requests and manual
dispatches. Its requests use no GitHub token, cookie or application credentials.

## Recovery and handoff

If a new destination is unavailable, restore the last verified public target and mark the entry for owner review. Preserve the historical migration evidence.

## Source and test references

- [docs/catalog.json](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/catalog.json)
- [docs/migrations/README.md](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/migrations/README.md)
- [docs/program.md](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/program.md)
- [scripts/check-catalog.py](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/scripts/check-catalog.py)
