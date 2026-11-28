"""Exercise reference-only art checks against real staged packages."""

import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zlib

ROOT = next(path for path in Path(__file__).resolve().parents if (path / 'tools/mod_cli.py').is_file())
sys.path.insert(0, str(ROOT / 'tools'))
import mod_cli


def png_pixel(rgb):
    def chunk(name, body):
        return struct.pack('>I', len(body)) + name + body + struct.pack('>I', zlib.crc32(name + body))

    header = struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
            + chunk(b'IDAT', zlib.compress(b'\0' + bytes(rgb))) + chunk(b'IEND', b''))


class ArtReferencePackagingTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name).resolve()
        self.registry = self.project / '.local/art-references.json'
        self.keep = png_pixel((200, 100, 50))
        self.reference = png_pixel((0, 0, 0))
        self.put('About/About.xml', b'<ModMetaData><name>Art Fixture</name><author>Test</author>'
                 b'<packageId>fixture.art</packageId><supportedVersions><li>1.6</li>'
                 b'<li>1.7</li></supportedVersions></ModMetaData>')
        mod_cli.write_json(self.project / 'config/mod.json', {
            'version': '1.6', 'assemblyName': 'ArtFixture', 'targets': {'1.7': {}},
        })
        self.put('Textures/release.png', self.keep)

    def put(self, name, data):
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def register(self, *entries):
        mod_cli.write_json(self.registry, {'schema': 1, 'references': list(entries)})

    def package(self):
        return mod_cli.package(self.project, mod_cli.config(self.project))

    def test_real_stage_blocks_renamed_reference_in_another_supported_version(self):
        name = '.local/art-references/body_south.png'
        sha256 = hashlib.sha256(self.reference).hexdigest()
        self.put(name, self.reference)
        self.register({'path': name, 'sha256': sha256})

        clean = self.package()
        self.assertTrue(clean['passed'], clean)
        self.assertEqual(1, clean['referenceArtCheck']['registeredHashes'])
        receipt = Path(clean['directory']).parent / 'release-receipt.json'
        manifest = json.loads((receipt.parent / 'manifest.json').read_text(encoding='utf-8'))
        self.assertIn('Textures/release.png', manifest)
        self.assertNotIn(name, manifest)
        self.assertNotIn(sha256, manifest.values())

        renamed = '1.7/Textures/Things/Apparel/Armor_south.png'
        self.put(renamed, self.reference)
        result = subprocess.run(
            [sys.executable, '-B', '-X', 'utf8', str(ROOT / 'tools/mod_cli.py'), 'package',
             '--root', str(self.project), '--target', '1.6', '--json'],
            capture_output=True, encoding='utf-8', check=False,
        )
        self.assertEqual(1, result.returncode, result.stderr or result.stdout)
        report = json.loads(result.stdout)
        self.assertFalse(report['passed'])
        self.assertIn(f'{renamed} (registered SHA-256 {sha256})', report['errors'][0]['message'])
        self.assertTrue(receipt.is_file())
        self.assertTrue(Path(clean['zip']).is_file())
        self.assertEqual([receipt.parent], list(receipt.parent.parent.iterdir()))

    def test_registered_release_path_is_blocked_even_if_edited(self):
        path = 'Textures/release.png'
        self.register({'path': path, 'sha256': hashlib.sha256(self.reference).hexdigest()})
        with self.assertRaisesRegex(ValueError, f'{path} .*registered path'):
            self.package()
        self.assertEqual([], list((self.project / '.local/releases').iterdir()))

    def test_optional_registry_records_no_list_behavior_and_validates_entries(self):
        result = self.package()
        self.assertTrue(result['passed'], result)
        self.assertNotIn('referenceArtCheck', result)
        self.register({'sha256': 'typo'})
        with self.assertRaisesRegex(ValueError, 'expected a SHA-256 hash'):
            self.package()


if __name__ == '__main__':
    unittest.main()
