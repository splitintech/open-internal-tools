"""Regression tests for offline catalog drift."""
import json
import runpy
import shutil
import tempfile
import unittest
from pathlib import Path

CHECKER = runpy.run_path(str(Path(__file__).with_name('check-catalog.py')))


class CatalogTest(unittest.TestCase):
    def setUp(self):
        checkout = tempfile.TemporaryDirectory()
        self.addCleanup(checkout.cleanup)
        self.root = Path(checkout.name) / 'catalog'
        shutil.copytree(CHECKER['ROOT'], self.root, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        self.catalog = self.root / 'docs/catalog.json'
        self.data = json.loads(self.catalog.read_text(encoding='utf-8'))

    def check_failure(self, message):
        self.catalog.write_text(json.dumps(self.data), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, message):
            CHECKER['validate'](self.root)

    def test_current_catalog(self):
        self.assertEqual(CHECKER['validate'](self.root), 14)

    def test_duplicate_id(self):
        self.data['products'][1]['id'] = self.data['products'][0]['id']
        self.check_failure('Duplicate catalog ID: airdrop-qr')

    def test_renamed_repository_cannot_use_former_destination(self):
        product = next(item for item in self.data['products'] if item['id'] == 'my-circle')
        product['repository'] = product['migration_repository']
        self.check_failure('Stale or incorrect repository for my-circle')

    def test_guide_must_belong_to_current_repository(self):
        product = next(item for item in self.data['products'] if item['id'] == 'revolver')
        product['guide'] = product['guide'].replace('/revolver/', '/ideation-loop-system/')
        self.check_failure('Stale or invalid guide for revolver')

    def test_display_name_drift_in_readme(self):
        readme = self.root / 'README.md'
        old = '[Mark Baum](https://github.com/splitintech/mark-baum) |'
        readme.write_text(readme.read_text(encoding='utf-8').replace(old, old.replace('Mark Baum', 'JPMC Zelle Quick Pay')), encoding='utf-8')
        self.check_failure('README project rows drifted')

    def test_migration_source_cannot_change(self):
        product = next(item for item in self.data['products'] if item['id'] == 'chan-ka-kui')
        product['historical_source'] = product['historical_source'].replace('f5ec32bc', '00000000')
        self.check_failure('Migration source changed for verification-adapter-sdk')
