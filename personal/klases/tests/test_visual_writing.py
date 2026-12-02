"""Exercise the packaging checker with isolated files; these are not writing-quality tests."""

from contextlib import redirect_stderr, redirect_stdout
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check-visual-writing.py'
SPEC = importlib.util.spec_from_file_location('visual_writing_check', SCRIPT)
assert SPEC is not None and SPEC.loader is not None
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class VisualWritingPackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.space = Path(self.temp.name)
        self.source = self.space / checker.SOURCE
        self.source.parent.mkdir(parents=True)
        self.source.write_text('# Shared principles\n\nPreserve the important qualification.\n')
        for name in checker.SKILLS:
            bundle = self.space / 'skills' / name
            (bundle / 'references').mkdir(parents=True)
            (bundle / checker.REFERENCE).write_bytes(self.source.read_bytes())
            (bundle / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: Explain a document clearly.\n---\n'
                '# Write clearly\n\nRead [principles](references/principles.md).\n'
            )

    def entry(self, name=checker.SKILLS[0]):
        return self.space / 'skills' / name / 'SKILL.md'

    def test_valid_package_is_accepted_without_writes(self):
        before = {p.relative_to(self.space): p.read_bytes() for p in self.space.rglob('*') if p.is_file()}
        self.assertEqual(checker.check(self.space), [])
        after = {p.relative_to(self.space): p.read_bytes() for p in self.space.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_each_distribution_copy_is_checked(self):
        for name in checker.SKILLS:
            with self.subTest(skill=name):
                copy = self.space / 'skills' / name / checker.REFERENCE
                copy.write_text('Stale copy\n')
                self.assertIn(f'{name}: shared reference differs from maintained source', checker.check(self.space))
                copy.write_bytes(self.source.read_bytes())

    def test_source_change_requires_refreshing_both_copies(self):
        self.source.write_text('# Updated source\n')
        self.assertEqual(sum('differs' in e for e in checker.check(self.space)), 2)

    def test_missing_source_is_reported(self):
        self.source.unlink()
        self.assertIn('cannot read shared source', checker.check(self.space)[0])

    def test_missing_distribution_copy_is_reported(self):
        (self.space / 'skills' / checker.SKILLS[0] / checker.REFERENCE).unlink()
        self.assertTrue(any('cannot read shared reference' in e for e in checker.check(self.space)))

    def test_missing_entry_point_is_reported(self):
        self.entry().unlink()
        self.assertTrue(any('cannot read SKILL.md' in e for e in checker.check(self.space)))

    def test_wrong_name_is_reported(self):
        p = self.entry()
        p.write_text(p.read_text().replace('name: visual-markdown-writing', 'name: wrong'))
        self.assertTrue(any('does not match folder' in e for e in checker.check(self.space)))

    def set_description(self, description):
        p = self.entry()
        p.write_text(p.read_text().replace('description: Explain a document clearly.', f'description: {description}'))

    def test_description_with_trigger_phrases_is_accepted(self):
        self.set_description('Explain a document clearly. Use when ' + 'a reader asks for a clearer note, ' * 11)
        self.assertEqual(checker.check(self.space), [])

    def test_description_over_spec_limit_is_reported(self):
        self.set_description('x' * 1025)
        self.assertTrue(any('overlong description' in e for e in checker.check(self.space)))

    def test_missing_reference_link_is_reported(self):
        p = self.entry()
        p.write_text(p.read_text().replace('[principles](references/principles.md)', 'principles'))
        self.assertTrue(any('does not link' in e for e in checker.check(self.space)))

    def test_missing_local_resource_is_reported(self):
        p = self.entry()
        p.write_text(p.read_text() + '\nRead [more](references/missing.md).\n')
        self.assertTrue(any('missing local resource' in e for e in checker.check(self.space)))

    def test_resource_outside_installed_bundle_is_rejected(self):
        p = self.entry()
        p.write_text(p.read_text() + '\nRead [outside](../../writing/source.md).\n')
        self.assertTrue(any('escapes installed bundle' in e for e in checker.check(self.space)))

    def test_fenced_example_is_not_treated_as_a_resource(self):
        p = self.entry()
        p.write_text(p.read_text() + '\n```markdown\n![Example](./illustrative.svg)\n```\n')
        self.assertEqual(checker.check(self.space), [])

    def test_cli_returns_nonzero_for_distribution_drift(self):
        (self.space / 'skills' / checker.SKILLS[1] / checker.REFERENCE).write_text('drift\n')
        errors = io.StringIO()
        with redirect_stderr(errors), redirect_stdout(io.StringIO()):
            status = checker.main(['--space', str(self.space)])
        self.assertEqual(status, 1)
        self.assertIn('differs from maintained source', errors.getvalue())


if __name__ == '__main__':
    unittest.main()
