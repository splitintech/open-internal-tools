#!/usr/bin/env python3
"""Validate the catalog, its public tables and retained historical records offline."""
import json
import pathlib
import re
from urllib.parse import unquote, urlsplit


ROOT = pathlib.Path(__file__).resolve().parents[1]
GITHUB_ORG = 'https://github.com/splitintech/'
HUB = GITHUB_ORG + 'open-internal-tools'
SLUG = r'[a-z0-9]+(?:-[a-z0-9]+)*'
SHA = r'[0-9a-f]{40}'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_rows(rows, key, label):
    result = {}
    for row in rows:
        value = row[key]
        require(value not in result, f'Duplicate {label}: {value}')
        result[value] = row
    return result


def table_rows(document, heading):
    section = document.split(heading, 1)[1].split('\n## ', 1)[0]
    return [line for line in section.splitlines() if line.startswith(('| [', '| `'))]


def product_row(item):
    return (
        f"| [{item['name']}]({item['repository']}) | {item['distribution']} | "
        f"{item['runtime']} | {item['description']} | {item['limitations']} | {item['owner']} | "
        f"[README]({item['documentation']}) · [Guide]({item['guide']}) |"
    )


def migration_row(item):
    commit = item['migration_commit']
    return (
        f"| `{item['former_directory']}` | [{item['name']}]({item['repository']}) | "
        f"[Source snapshot]({item['historical_source']}) | "
        f"[{commit[:8]}]({item['repository']}/commit/{commit}) |"
    )


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def validate(root):
    products = read_json(root / 'docs/catalog.json')['products']
    readme = (root / 'README.md').read_text(encoding='utf-8')
    index = (root / 'docs/migrations/README.md').read_text(encoding='utf-8')
    by_id = unique_rows(products, 'id', 'catalog ID')
    by_folder = unique_rows(products, 'former_directory', 'former directory')
    by_destination = unique_rows(products, 'migration_repository', 'historical destination')
    require(len(products) == 14, 'Expected all 14 migrated products')
    retired_ids = by_folder.keys() - by_id.keys()

    for item in products:
        project_id = item['id']
        folder = item['former_directory']
        repository = item['repository']
        require(re.fullmatch(SLUG, project_id), f'Invalid catalog ID: {project_id}')
        require(re.fullmatch(SLUG, folder), f'Invalid former directory: {folder}')
        require(not (root / folder).exists(), f'Retired product folder reintroduced: {folder}')
        require(repository == GITHUB_ORG + project_id, f'Stale or incorrect repository for {project_id}: {repository}')
        require(folder == project_id or folder in retired_ids, f'Historical ID reused by another product: {folder}')
        for field in ('name', 'distribution', 'runtime', 'description', 'limitations', 'owner'):
            require(item[field].strip() and not re.search(r'[\r\n|]', item[field]), f'Invalid {field} for {project_id}')
        require(item['documentation'] == repository + '/blob/HEAD/README.md', f'Stale README target for {project_id}')
        require(
            re.fullmatch(re.escape(repository) + r'/blob/HEAD/docs/(?:[a-z0-9_-]+/)*[a-z0-9_-]+\.md', item['guide']),
            f'Stale or invalid guide for {project_id}: {item["guide"]}',
        )
        require(re.fullmatch(SHA, item['migration_commit']), f'Invalid migration commit for {project_id}')
        require(
            re.fullmatch(re.escape(HUB) + r'/tree/' + SHA + '/' + re.escape(folder), item['historical_source']),
            f'Invalid historical source for {project_id}',
        )

    historical = []
    for filename, count in [('2026-10-29.json', 9), ('2026-10-29-remaining.json', 4)]:
        ledger = read_json(root / 'docs/migrations' / filename)
        require(len(ledger['products']) == count, f'Unexpected size for migration ledger {filename}')
        historical.extend(ledger['products'])
    history_by_folder = unique_rows(historical, 'product', 'ledger product')
    require(history_by_folder.keys() == by_folder.keys() - {'react-mobile-interactions'}, 'Catalog and ledger folders differ')
    for folder, record in history_by_folder.items():
        current = by_folder[folder]
        require(record['repository'] == current['migration_repository'], f'Migration repository changed for {folder}')
        require(record['commit'] == current['migration_commit'], f'Migration commit changed for {folder}')
        source = f"{HUB}/tree/{record['source_commit']}/{folder}"
        require(source == current['historical_source'], f'Migration source changed for {folder}')

    # Moggridge stores its provenance at the destination, outside the two ledgers.
    moggridge = by_folder['react-mobile-interactions']
    require(moggridge['migration_repository'] == GITHUB_ORG + 'moggridge', 'Moggridge migration destination changed')
    require(
        moggridge['historical_source'] == HUB + '/tree/3e34ca2cb722e5970b6659c1d48e00363c2ed315/react-mobile-interactions',
        'Moggridge historical source changed',
    )

    protection = read_json(root / 'docs/repository-protection.json')['repositories']
    snapshot = unique_rows(protection, 'url', 'protection snapshot URL')
    require(snapshot.keys() == by_destination.keys(), 'Historical protection URLs and migration destinations differ')
    for url, item in snapshot.items():
        name = item['repository']
        require(url == 'https://github.com/' + name, f'Invalid protection snapshot URL for {name}')
        require(item['main_commit'] == by_destination[url]['migration_commit'], f'Snapshot and migration commits differ for {name}')
        require(item['enforcement'] == 'active' and item['bypass_actors'] == [], f'Invalid protection snapshot for {name}')
        require(item['conditions'] == {'ref_name': {'include': ['~DEFAULT_BRANCH'], 'exclude': []}}, f'Invalid protection conditions for {name}')
        require(item['ruleset_id'] > 0 and item['ruleset_url'] == f"{url}/rules/{item['ruleset_id']}", f'Invalid ruleset link for {name}')
        rules = unique_rows(item['rules'], 'type', 'rule type')
        require({'deletion', 'non_fast_forward', 'pull_request', 'required_status_checks'} <= rules.keys(), f'Missing protection rule for {name}')
        status = rules['required_status_checks']['parameters']
        require(status['strict_required_status_checks_policy'] is True and status['required_status_checks'], f'Missing strict checks for {name}')
        for check in status['required_status_checks']:
            require(check['integration_id'] == 15368 and check['context'] not in {'publish', 'Dependabot'}, f'Invalid recorded check for {name}')

    require(table_rows(readme, '## Projects\n') == [product_row(item) for item in products], 'README project rows drifted from docs/catalog.json')
    require(table_rows(index, '# Migration index\n') == [migration_row(item) for item in products], 'Migration index rows drifted from docs/catalog.json')

    former_destinations = by_destination.keys() - {item['repository'] for item in products}
    for target in re.findall(r'\]\(([^)]+)\)', readme):
        url = urlsplit(target)
        repository = '/'.join(url.path.strip('/').split('/')[:2])
        require(f'{url.scheme}://{url.netloc}/{repository}' not in former_destinations, f'Stale README link: {target}')

    require(not list(root.glob('*/package.json')), 'Product manifests do not belong in the hub')
    for name in ('assert-release-tag.mjs', 'create-release-tag.sh', 'oidc-npm-publish.mjs'):
        require(not (root / 'scripts' / name).exists(), f'Retired release helper: {name}')
    workflows = {p.name for p in (root / '.github/workflows').iterdir()}
    require(workflows == {'catalog.yml'}, 'The hub workflow should be limited to catalog.yml')

    for document in root.rglob('*.md'):
        if '.git' in document.relative_to(root).parts:
            continue
        source = document.read_text(encoding='utf-8')
        targets = re.findall(r'\]\(([^)]+)\)', source) + re.findall(r'<img[^>]+src="([^"]+)"', source)
        for target in targets:
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            require((document.parent / unquote(url.path)).exists(), f'Broken local link: {document.relative_to(root)} -> {target}')
    return len(products)


if __name__ == '__main__':
    try:
        count = validate(ROOT)
    except (ValueError, KeyError, OSError, IndexError, AttributeError, TypeError) as error:
        raise SystemExit(f'Catalog: {error}') from None
    print(f'{count} current catalog entries, migration records, protection snapshots and local documentation links verified.')
