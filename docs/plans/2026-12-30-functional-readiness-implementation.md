# open-internal-tools implementation and acceptance plan

30 December 2026 · Proposed work · [Functional readiness audit](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/open-internal-tools/commit/228395b5f99e401053725debcd4c0b5f916d02cd).

**Starting point.** The migration catalog passed its validator. It is usable as a directory.

**Accountable roles.** Catalog maintainer for entries and migrations. Each destination repository owns its release facts.

**Prepare before starting.** Use the machine-readable catalog, migration ledger, current destination repository names and an anonymous browser session.

## Remaining audit items

| Audited workflow | Open work recorded in the audit | Steps |
| --- | --- | --- |
| Find the owner | When a repository is renamed, check the destination URL and migration record together. | 1, 2, 3, 4 |
| Assess a product | The hub has no runtime to exercise. Its green check cannot establish product behavior or provider availability. | 2, 4 |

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

## Verification

- Run the repository catalog and migration consistency check. `python3 scripts/check-catalog.py`.

## Recovery and handoff

If a new destination is unavailable, restore the last verified public target and mark the entry for owner review. Preserve the historical migration evidence.

## Source and test references

- [docs/catalog.json](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/catalog.json)
- [docs/migrations/README.md](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/migrations/README.md)
- [docs/program.md](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/docs/program.md)
- [scripts/check-catalog.py](https://github.com/splitintech/open-internal-tools/blob/228395b5f99e401053725debcd4c0b5f916d02cd/scripts/check-catalog.py)
