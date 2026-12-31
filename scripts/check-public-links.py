#!/usr/bin/env python3
"""Check signed-out navigation for the catalog and its public migration index."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urlsplit
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
RETRYABLE = {429, 502, 503, 504}
PUBLIC_HOSTS = {'github.com', 'www.splitin.net'}


class RepositoryMetadata(HTMLParser):
    """Read GitHub's server-rendered repository identity."""

    repository = None

    def handle_starttag(self, tag, attributes):
        if tag == 'meta':
            attributes = dict(attributes)
            if attributes.get('name') == 'octolytics-dimension-repository_nwo':
                self.repository = attributes.get('content')


def links_to_check():
    products = json.loads((ROOT / 'docs/catalog.json').read_text(encoding='utf-8'))['products']
    expected = {}
    for document in ['README.md', 'CONTRIBUTING.md', 'docs/migrations/README.md']:
        source = (ROOT / document).read_text(encoding='utf-8')
        for url in re.findall(r'\]\((https://[^)]+)\)', source):
            url, _ = urldefrag(url)
            expected[url] = url

    for item in products:
        repository = item['repository']
        for url in (repository, item['documentation'], item['guide'], item['historical_source']):
            expected[url] = url
        migrated_commit = f"{repository}/commit/{item['migration_commit']}"
        expected[migrated_commit] = migrated_commit
        historical_repository = item['migration_repository']
        if historical_repository != repository:
            expected[historical_repository] = repository
            expected[f"{historical_repository}/commit/{item['migration_commit']}"] = migrated_commit
    return expected


def fetch(url):
    request = Request(url, headers={'User-Agent': 'Open-Internal-Tools-Catalog/1.0', 'Accept': 'text/html'})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                return response.status, response.geturl(), response.read(4_000_000).decode('utf-8', errors='replace')
        except HTTPError as error:
            if error.code not in RETRYABLE or attempt == 2:
                return error.code, error.geturl(), ''
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
        sleep(2 ** attempt)


def check(pair):
    url, target = pair
    receipt = {'url': url, 'expected': target}
    expected = urlsplit(target)
    if expected.scheme != 'https' or expected.netloc not in PUBLIC_HOSTS:
        return dict(receipt, error='Unsupported public link host')
    try:
        status, final_url, page = fetch(url)
    except (URLError, TimeoutError) as error:
        return dict(receipt, error=str(error))

    receipt.update(status=status, final=final_url)
    if status != 200:
        return dict(receipt, error=f'HTTP {status}')

    final = urlsplit(final_url)
    if final.scheme != 'https' or final.netloc != expected.netloc:
        return dict(receipt, error='Unexpected final host')
    if expected.netloc == 'github.com':
        metadata = RepositoryMetadata()
        metadata.feed(page)
        repository = '/'.join(expected.path.strip('/').split('/')[:2])
        receipt['repository'] = metadata.repository
        if metadata.repository != repository or final.path.rstrip('/') != expected.path.rstrip('/'):
            return dict(receipt, error='Unexpected GitHub repository or path')
    elif final.path.rstrip('/') != expected.path.rstrip('/'):
        return dict(receipt, error='Unexpected final public page')
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipts', type=Path, help='Write JSON results to this path')
    args = parser.parse_args()
    targets = links_to_check()
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check, sorted(targets.items())))
    if args.receipts:
        evidence = {'checked_at': datetime.now(timezone.utc).isoformat(), 'authenticated': False, 'links': results}
        args.receipts.write_text(json.dumps(evidence, indent=2) + '\n', encoding='utf-8')
    failures = [result for result in results if 'error' in result]
    for failure in failures:
        print(f"{failure['url']} -> {failure.get('final', '(no response)')}: {failure['error']}")
    print(f'{len(results) - len(failures)}/{len(results)} signed-out links resolved to their expected targets.')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
