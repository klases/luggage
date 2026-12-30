"""Exercise the visual writing packaging checker with an isolated package."""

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
SKILLS = ('visual-markdown-writing', 'visual-html-reports')


class VisualWritingPackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.space = Path(self.temp.name) / 'klases'
        self.writing = self.space / 'writing'
        self.writing.mkdir(parents=True)
        self.principles = self.writing / 'visual-writing-principles.md'
        self.principles.write_text('# Shared principles\n\nPreserve the important qualification.\n')
        self.policy = self.writing / 'writing-policy.md'
        self.policy.write_text('# Policy\n\nSee the [word list](developer-word-list.md).\n')
        self.words = self.writing / 'developer-word-list.md'
        self.words.write_text('# Word list\n\nPrefer established terms.\n')
        for name in SKILLS:
            entry = self.entry(name)
            entry.parent.mkdir(parents=True)
            entry.write_text(
                f'---\nname: {name}\ndescription: Explain a document clearly.\n---\n'
                '# Write clearly\n\n'
                'Read the [principles](../../writing/visual-writing-principles.md) '
                'and [policy](../../writing/writing-policy.md).\n'
            )

    def entry(self, name=SKILLS[0]):
        return self.space / 'skills' / name / 'SKILL.md'

    def test_both_skills_can_use_shared_writing_files_in_the_package(self):
        before = {p.relative_to(self.space): p.read_bytes() for p in self.space.rglob('*') if p.is_file()}
        self.assertEqual(checker.check(self.space), [])
        after = {p.relative_to(self.space): p.read_bytes() for p in self.space.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_missing_shared_source_is_reported(self):
        for path in (self.principles, self.policy, self.words):
            with self.subTest(path=path.name):
                original = path.read_bytes()
                path.unlink()
                errors = checker.check(self.space)
                self.assertIn(f'writing/{path.name}: cannot read file (FileNotFoundError)', errors)
                path.write_bytes(original)

    def test_empty_shared_source_is_rejected(self):
        self.words.write_text('\n')
        self.assertIn('writing/developer-word-list.md: shared source is empty', checker.check(self.space))

    def test_missing_entry_point_is_reported(self):
        self.entry().unlink()
        self.assertIn(
            'skills/visual-markdown-writing/SKILL.md: cannot read file (FileNotFoundError)',
            checker.check(self.space),
        )

    def test_wrong_name_is_rejected(self):
        p = self.entry()
        p.write_text(p.read_text().replace('name: visual-markdown-writing', 'name: wrong'))
        self.assertIn('visual-markdown-writing: declared name does not match folder', checker.check(self.space))

    def set_description(self, description):
        p = self.entry()
        p.write_text(p.read_text().replace('description: Explain a document clearly.', f'description: {description}'))

    def test_description_with_trigger_phrases_is_accepted(self):
        self.set_description('Explain a document clearly. Use when ' + 'a reader asks for a clearer note, ' * 11)
        self.assertEqual(checker.check(self.space), [])

    def test_description_over_spec_limit_is_rejected(self):
        self.set_description('x' * 1025)
        self.assertIn('visual-markdown-writing: missing or overlong description', checker.check(self.space))

    def test_entry_points_must_link_to_policy_and_principles(self):
        for name in SKILLS:
            for filename in ('writing-policy.md', 'visual-writing-principles.md'):
                with self.subTest(skill=name, missing_link=filename):
                    entry = self.entry(name)
                    original = entry.read_text()
                    entry.write_text(original.replace(f'(../../writing/{filename})', ''))
                    self.assertIn(
                        f'skills/{name}/SKILL.md: does not link to shared source: writing/{filename}',
                        checker.check(self.space),
                    )
                    entry.write_text(original)

    def test_policy_must_link_to_word_list(self):
        self.policy.write_text('# Writing policy\n\nPrefer established terms.\n')
        self.assertIn(
            'writing/writing-policy.md: does not link to shared source: writing/developer-word-list.md',
            checker.check(self.space),
        )

    def test_missing_local_resource_is_reported(self):
        p = self.entry()
        p.write_text(p.read_text() + '\nRead [more](references/missing.md).\n')
        self.assertTrue(any('missing local resource' in e for e in checker.check(self.space)))

    def test_resource_outside_installed_package_is_rejected(self):
        p = self.entry()
        p.write_text(p.read_text() + '\nRead [outside](../../../other-space/source.md).\n')
        self.assertTrue(any('escapes installed package' in e for e in checker.check(self.space)))

    def test_symlink_to_shared_source_outside_installed_package_is_rejected(self):
        target = self.space.parent / 'outside.md'
        target.write_text('# Another word list\n')
        self.words.unlink()
        self.words.symlink_to(target)
        self.assertIn('writing/developer-word-list.md: resource escapes installed package', checker.check(self.space))

    def test_fenced_example_is_not_treated_as_a_resource(self):
        p = self.entry()
        p.write_text(p.read_text() + '\n```markdown\n![Example](./illustrative.svg)\n```\n')
        self.assertEqual(checker.check(self.space), [])

    def test_cli_returns_nonzero_for_missing_shared_source(self):
        self.words.unlink()
        errors = io.StringIO()
        with redirect_stderr(errors), redirect_stdout(io.StringIO()):
            status = checker.main(['--space', str(self.space)])
        self.assertEqual(status, 1)
        self.assertIn('writing/developer-word-list.md: cannot read file', errors.getvalue())


if __name__ == '__main__':
    unittest.main()
