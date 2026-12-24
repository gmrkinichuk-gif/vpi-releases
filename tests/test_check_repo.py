"""Tests of tools/check_repo.py. Every "secret" here is invented, built at run time and valid nowhere."""

import hashlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import check_repo  # noqa: E402

VERSION = '9.8.7'
TAG = 'v' + VERSION
# Built from parts so this file itself holds no secret-shaped text.
FAKE_TOKEN = 'gh' + 'p_' + 'Q7fakeTOKENforVPItests' + '0' * 20
FAKE_KEY = '-----BEGIN ' + 'OPENSSH PRIVATE KEY-----\nZmFrZQ==\n-----END OPENSSH PRIVATE KEY-----\n'
MARKER = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"%s","wot":"2.4.2.0"} -->' % VERSION


def git(folder, *args):
    subprocess.run(['git', '-C', str(folder)] + list(args), check=True, capture_output=True)


def sums(files):
    return ''.join('{}  {}\n'.format(hashlib.sha256(data).hexdigest(), name) for name, data in sorted(files.items()))


def release_assets():
    files = {name: 'fixture {}'.format(name).encode('ascii') for name in check_repo.release_files(VERSION)}
    files[check_repo.NOTES] = ('# VPI {}\n\n{}\n'.format(VERSION, MARKER)).encode('utf-8')
    return files


class RepoTestCase(unittest.TestCase):
    def setUp(self):
        self.temp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.temp, ignore_errors=True)
        self.repo = self.temp / 'repo'
        self.repo.mkdir()
        for name in sorted(check_repo.ALLOWED - {'LEGAL-SHA256.txt'}):
            source = ROOT / name
            target = self.repo / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_file():
                shutil.copyfile(source, target)
            else:
                target.write_text('# {}\n'.format(name), encoding='ascii')
        self.pin()
        git(self.repo, 'init', '-q', '-b', 'main')
        git(self.repo, 'config', 'user.email', 'test@example.invalid')
        git(self.repo, 'config', 'user.name', 'Test')
        self.commit('base')

    def pin(self):
        text = ''.join('{}  {}\n'.format(hashlib.sha256((self.repo / name).read_bytes()).hexdigest(), name)
                       for name in check_repo.LEGAL)
        (self.repo / check_repo.LEGAL_SUMS).write_text(text, encoding='ascii')

    def commit(self, message):
        git(self.repo, 'add', '-A')
        git(self.repo, 'commit', '-q', '--allow-empty', '-m', message)

    def write(self, name, data):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))

    def findings(self, base=None):
        git(self.repo, 'add', '-A')
        return check_repo.run(self.repo, base)

    def assertFinds(self, text, findings):
        self.assertTrue(any(text in item for item in findings), findings)


class FileTests(RepoTestCase):
    def test_clean_repository_passes(self):
        self.assertEqual(self.findings(), [])

    def test_this_repository_passes(self):
        result = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--is-inside-work-tree'], capture_output=True)
        if result.returncode != 0:
            self.skipTest('not a git checkout')
        self.assertEqual(check_repo.run(ROOT), [])

    def test_foreign_files_are_rejected(self):
        for name in ('src/vpi/client.py', 'server/vpi_server.py', 'VPI-Server.zip', 'VPI-1.0.4-EU.zip',
                     'dist/VPI-Setup-1.0.4-EU-Public.exe', 'REPORT-UK.md', 'docs/research.csv', '.env',
                     'config.json', 'notes.txt'):
            with self.subTest(name=name):
                self.write(name, 'x')
                self.assertFinds(name + ': is not allowed', self.findings())
                (self.repo / name).unlink()

    def test_documentation_is_allowed(self):
        self.write('docs/install.md', '# Install\n')
        self.write('docs/install.uk.md', '# Встановлення\n')
        self.write('docs/images/banner.png', b'\x89PNG fixture')
        self.assertEqual(self.findings(), [])

    def test_secrets_are_found_but_never_shown(self):
        for text in ('token = ' + FAKE_TOKEN, FAKE_KEY, 'VPI_SERVER_SECRET=not-a-real-secret-123\n'):
            with self.subTest(text=text[:12]):
                self.write('docs/leak.md', text)
                findings = self.findings()
                self.assertFinds('docs/leak.md: looks like', findings)
                self.assertFalse(any(FAKE_TOKEN in item or 'ZmFrZQ' in item or 'not-a-real' in item
                                     for item in findings))

    def test_private_traces_are_rejected(self):
        for text in ('See F:\\VPI-GitHub\\dist\\', 'cd /opt/vpi/server', 'https://api.worldoftanks.eu/wot/',
                     'server = ThreadingHTTPServer'):
            with self.subTest(text=text):
                self.write('docs/notes.md', text)
                self.assertFinds('docs/notes.md: contains', self.findings())

    def test_licence_mismatch_is_rejected(self):
        self.write('LICENSE.uk.md', 'змінено')
        self.assertFinds('LICENSE.uk.md: differs from the pinned', self.findings())
        (self.repo / 'PRIVACY.md').unlink()
        self.assertFinds('PRIVACY.md: is missing', self.findings())

    def test_missing_pins_are_rejected(self):
        (self.repo / check_repo.LEGAL_SUMS).unlink()
        self.assertFinds(check_repo.LEGAL_SUMS, self.findings())

    def test_ledger_entry_format(self):
        files = release_assets()
        self.write('releases/{}.sha256'.format(TAG), sums(files))
        self.assertEqual(self.findings(), [])
        files['VPI-Server.zip'] = b'server'
        self.write('releases/{}.sha256'.format(TAG), sums(files))
        self.assertFinds('must list exactly', self.findings())
        self.write('releases/{}.sha256'.format(TAG), 'not a checksum\n')
        self.assertFinds('format', self.findings())


class LedgerHistoryTests(RepoTestCase):
    def test_new_entry_may_be_added(self):
        self.write('releases/{}.sha256'.format(TAG), sums(release_assets()))
        self.commit('add')
        self.assertEqual(self.findings('HEAD~1'), [])

    def test_published_entry_cannot_change(self):
        files = release_assets()
        self.write('releases/{}.sha256'.format(TAG), sums(files))
        self.commit('publish')
        files['vpi.index_{}.wotmod'.format(VERSION)] = b'changed package'
        self.write('releases/{}.sha256'.format(TAG), sums(files))
        self.commit('reuse tag')
        self.assertFinds('tag already published', self.findings('HEAD~1'))

    def test_published_entry_cannot_be_removed(self):
        self.write('releases/{}.sha256'.format(TAG), sums(release_assets()))
        self.commit('publish')
        (self.repo / 'releases/{}.sha256'.format(TAG)).unlink()
        self.commit('remove')
        self.assertFinds('tag already published', self.findings('HEAD~1'))


class ReleaseTests(RepoTestCase):
    def setUp(self):
        super(ReleaseTests, self).setUp()
        self.files = release_assets()
        self.write('releases/{}.sha256'.format(TAG), sums(self.files))
        self.assets = self.temp / 'assets'
        self.assets.mkdir()
        for name, data in self.files.items():
            (self.assets / name).write_bytes(data)
        (self.assets / check_repo.SUMS).write_text(sums(self.files), encoding='ascii')
        self.body = '# VPI {}\n\n{}\n'.format(VERSION, MARKER)

    def check(self, tag=TAG, body=None):
        return check_repo.run(self.repo, release_dir=self.assets, tag=tag, body=self.body if body is None else body)

    def test_clean_release_passes(self):
        self.assertEqual(self.check(), [])

    def test_notes_asset_is_optional(self):
        (self.assets / check_repo.NOTES).unlink()
        self.assertEqual(self.check(), [])

    def test_foreign_asset_is_rejected(self):
        for name in ('VPI-Server.zip', 'VPI-{}-EU.zip'.format(VERSION), 'VPI-Setup-{}-EU.exe'.format(VERSION),
                     'REPORT-UK.md'):
            with self.subTest(name=name):
                (self.assets / name).write_bytes(b'private')
                self.assertFinds(name + ': is not a public release file', self.check())
                (self.assets / name).unlink()

    def test_changed_file_under_used_tag_is_rejected(self):
        (self.assets / 'VPI-{}-EU-Public.zip'.format(VERSION)).write_bytes(b'rebuilt')
        self.assertFinds('a changed file needs a new version', self.check())

    def test_regenerated_sums_do_not_help(self):
        changed = dict(self.files)
        changed['VPI-{}-EU-Public.zip'.format(VERSION)] = b'rebuilt'
        (self.assets / 'VPI-{}-EU-Public.zip'.format(VERSION)).write_bytes(b'rebuilt')
        (self.assets / check_repo.SUMS).write_text(sums(changed), encoding='ascii')
        self.assertFinds('a changed file needs a new version', self.check())

    def test_missing_file_is_rejected(self):
        (self.assets / 'vpi-native-ui_{}.wotmod'.format(VERSION)).unlink()
        self.assertFinds('is missing from the release', self.check())

    def test_release_without_ledger_entry_is_rejected(self):
        (self.repo / 'releases/{}.sha256'.format(TAG)).unlink()
        self.assertFinds('add the ledger entry', self.check())

    def test_compatibility_line_is_required(self):
        for body in ('# VPI', MARKER.replace('"public"', '"private"'), MARKER.replace('"EU"', '"NA"'),
                     MARKER.replace(VERSION, '1.0.0')):
            with self.subTest(body=body[:40]):
                self.assertFinds('vpi-release', self.check(body=body))

    def test_bad_tag_is_rejected(self):
        self.assertFinds('must be vX.Y.Z', self.check(tag='latest'))


class BundledReleaseTests(RepoTestCase):
    def test_exact_pinned_bundle_and_checksums(self):
        tag = 'v1.2.4'
        name = 'VPI-1.2.4-EU.zip'
        entry = sums({name: b'fixture archive'})
        self.write('releases/{}.sha256'.format(tag), entry)
        assets = self.temp / 'assets'
        assets.mkdir()
        (assets / name).write_bytes(b'fixture archive')
        (assets / check_repo.SUMS).write_text(entry, encoding='ascii')
        body = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"1.2.4","wot":"2.4.2.1"} -->'

        def verify():
            return check_repo.run(self.repo, release_dir=assets, tag=tag, body=body)

        self.assertEqual(self.findings(), [])
        self.assertEqual(verify(), [])
        (assets / 'VPI-Setup-1.2.4-EU.exe').write_bytes(b'extra')
        self.assertFinds('is not a public release file', verify())
        (assets / 'VPI-Setup-1.2.4-EU.exe').unlink()
        (assets / name).write_bytes(b'replaced')
        (assets / check_repo.SUMS).write_text(sums({name: b'replaced'}), encoding='ascii')
        self.assertFinds('a changed file needs a new version', verify())
        (assets / name).unlink()
        self.assertFinds('is missing from the release', verify())


class FeedReleaseTests(RepoTestCase):
    def test_exact_two_zip_layout_requires_unchanged_feed(self):
        tag = 'v1.2.6'
        feed = 'VPI-Stable-1.2.6-Feed.zip'
        files = {'VPI-1.2.6-EU.zip': b'manual', feed: b'signed feed'}
        ledger = sums(files)
        self.write('releases/{}.sha256'.format(tag), ledger)
        assets = self.temp / 'assets'
        assets.mkdir()
        for name, body in files.items():
            (assets / name).write_bytes(body)
        (assets / check_repo.SUMS).write_text(ledger, encoding='ascii')
        body = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"1.2.6","wot":"2.4.2.2"} -->'

        def verify():
            return check_repo.run(self.repo, release_dir=assets, tag=tag, body=body)

        self.assertEqual(self.findings(), [])
        self.assertEqual(verify(), [])
        (assets / feed).write_bytes(b'changed')
        self.assertFinds('a changed file needs a new version', verify())
        (assets / feed).unlink()
        self.assertFinds(feed + ': is missing from the release', verify())


class OptionalSetupReleaseTests(RepoTestCase):
    def test_setup_archive_requires_its_own_pin_without_rewriting_base_sums(self):
        tag = 'v1.2.7'
        addon = 'VPI-1.2.7-EU-Setup.zip'
        ledger_name = 'releases/v1.2.7-setup.sha256'
        files = {'VPI-1.2.7-EU.zip': b'manual', 'VPI-Stable-1.2.7-Feed.zip': b'signed'}
        original = sums(files)
        self.write('releases/v1.2.7.sha256', original)
        assets = self.temp / 'assets'
        assets.mkdir()
        for name, data in files.items():
            (assets / name).write_bytes(data)
        (assets / check_repo.SUMS).write_text(original, encoding='ascii')
        body = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"1.2.7","wot":"2.4.2.2"} -->'

        def verify():
            return check_repo.run(self.repo, release_dir=assets, tag=tag, body=body)

        self.assertEqual(verify(), [])
        (assets / addon).write_bytes(b'optional signed installer')
        self.assertFinds('is not a public release file', verify())
        self.write(ledger_name, sums({addon: b'optional signed installer'}))
        self.assertEqual(self.findings(), [])
        self.assertEqual(verify(), [])
        (assets / addon).write_bytes(b'changed')
        self.assertFinds('differs from ' + ledger_name, verify())
        (assets / addon).unlink()
        self.assertEqual(verify(), [])
        (assets / check_repo.SUMS).write_text(sums(dict(files, **{addon: b'changed'})), encoding='ascii')
        self.assertFinds('differs from v1.2.7.sha256', verify())



class SetupOnlyReleaseTests(RepoTestCase):
    def test_exact_published_setup_and_hash_only(self):
        for version in ('1.3.0', '1.3.1'):
            tag = 'v' + version
            name = 'VPI-{}-EU-Setup.zip'.format(version)
            files = {name: b'fixture signed Setup ZIP'}
            ledger = sums(files)
            self.write('releases/{}.sha256'.format(tag), ledger)
            assets = self.temp / ('assets-' + version)
            assets.mkdir()
            (assets / name).write_bytes(files[name])
            (assets / check_repo.SUMS).write_text(ledger)
            body = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"%s","wot":"2.4.2.2"} -->' % version
            def verify():
                return check_repo.run(self.repo, release_dir=assets, tag=tag, body=body)
            self.assertEqual(verify(), [])
            extra = assets / 'unexpected.zip'
            extra.write_bytes(b'extra')
            self.assertFinds('is not a public release file', verify())
            extra.unlink()
            (assets / name).write_bytes(b'tampered')
            self.assertFinds('a changed file needs a new version', verify())


class OptionalCompleteReleaseTests(RepoTestCase):
    def test_exact_complete_archive_requires_its_own_pin(self):
        tag = 'v1.3.1'
        addon = 'VPI-1.3.1-EU-Complete.zip'
        ledger_name = 'releases/v1.3.1-complete.sha256'
        files = {'VPI-1.3.1-EU-Setup.zip': b'original signed setup'}
        original = sums(files)
        self.write('releases/v1.3.1.sha256', original)
        assets = self.temp / 'assets'
        assets.mkdir()
        for name, data in files.items():
            (assets / name).write_bytes(data)
        (assets / check_repo.SUMS).write_text(original, encoding='ascii')
        body = '<!-- vpi-release: {"build":"public","region":"EU","vpi":"1.3.1","wot":"2.4.2.2"} -->'

        def verify():
            return check_repo.run(self.repo, release_dir=assets, tag=tag, body=body)

        self.assertEqual(verify(), [])
        (assets / addon).write_bytes(b'exact reviewed complete archive')
        self.assertFinds('is not a public release file', verify())
        self.write(ledger_name, sums({addon: b'exact reviewed complete archive'}))
        self.assertEqual(self.findings(), [])
        self.assertEqual(verify(), [])
        (assets / 'unexpected.zip').write_bytes(b'unknown')
        self.assertFinds('unexpected.zip: is not a public release file', verify())
        (assets / 'unexpected.zip').unlink()
        (assets / addon).write_bytes(b'changed')
        self.assertFinds('differs from ' + ledger_name, verify())
        (assets / addon).unlink()
        self.assertEqual(verify(), [])
        (assets / check_repo.SUMS).write_text(sums(dict(files, **{addon: b'changed'})), encoding='ascii')
        self.assertFinds('differs from v1.3.1.sha256', verify())

    def test_complete_pin_is_tag_specific(self):
        self.write('releases/v1.3.0-complete.sha256', sums({'VPI-1.3.0-EU-Complete.zip': b'unknown'}))
        self.assertFinds('is not allowed', self.findings())
        (self.repo / 'releases/v1.3.0-complete.sha256').unlink()
        self.write('releases/v1.3.1-complete.sha256', sums({'unexpected.zip': b'unknown'}))
        self.assertFinds('must pin the exact optional public archive only', self.findings())

    def test_complete_pin_is_append_only(self):
        name = 'releases/v1.3.1-complete.sha256'
        addon = 'VPI-1.3.1-EU-Complete.zip'
        self.write(name, sums({addon: b'original'}))
        self.commit('add complete pin')
        self.assertEqual(self.findings('HEAD~1'), [])
        self.write(name, sums({addon: b'changed'}))
        self.commit('change complete pin')
        self.assertFinds('tag already published', self.findings('HEAD~1'))

if __name__ == '__main__':
    unittest.main()
