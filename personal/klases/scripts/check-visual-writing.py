#!/usr/bin/env python3
"""Check the visual writing skills and their shared links inside the installed package."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


SKILLS = ('visual-markdown-writing', 'visual-html-reports')
PRINCIPLES = Path('writing/visual-writing-principles.md')
POLICY = Path('writing/writing-policy.md')
WORD_LIST = Path('writing/developer-word-list.md')
LINK = re.compile(r'\[[^\]\n]*\]\(([^)\s]+)\)')
DESCRIPTION_MAX = 1024  # Agent Skills spec limit.


def check(space):
    """Return packaging errors without changing files or reading outside the package."""
    space = Path(space).resolve()
    entries = {
        Path('skills') / name / 'SKILL.md': name
        for name in SKILLS
    }
    required_links = {entry: (POLICY, PRINCIPLES) for entry in entries}
    required_links[POLICY] = (WORD_LIST,)
    errors = []

    for document in (*entries, PRINCIPLES, POLICY, WORD_LIST):
        path = space / document
        if not path.resolve().is_relative_to(space):
            errors.append(f'{document}: resource escapes installed package')
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            errors.append(f'{document}: cannot read file ({exc.__class__.__name__})')
            continue

        if document in entries:
            name = entries[document]
            header = re.match(r'\A---\n(.*?)\n---\n(.+)', text, re.S)
            if not header:
                errors.append(f'{name}: missing frontmatter or body')
                continue
            declared = re.search(r'^name:\s*(.*?)\s*$', header[1], re.M)
            if not declared or declared[1] != name:
                errors.append(f'{name}: declared name does not match folder')
            description = re.search(r'^description:\s*(.*?)\s*$', header[1], re.M)
            if not description or not description[1] or len(description[1]) > DESCRIPTION_MAX:
                errors.append(f'{name}: missing or overlong description')
            text = header[2]
        elif not text.strip():
            errors.append(f'{document}: shared source is empty')

        # Only inspect prose links; code examples can contain illustrative Markdown paths.
        prose = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)
        targets = set()
        for destination in LINK.findall(prose):
            url = urlsplit(destination)
            if url.scheme in {'http', 'https', 'mailto'} or not url.path:
                continue
            resolved = (path.parent / unquote(url.path)).resolve()
            if not resolved.is_relative_to(space):
                errors.append(f'{document}: resource escapes installed package: {destination}')
            elif not resolved.is_file():
                errors.append(f'{document}: missing local resource: {destination}')
            else:
                targets.add(resolved)
        for required in required_links.get(document, ()):
            if (space / required).resolve() not in targets:
                errors.append(f'{document}: does not link to shared source: {required}')

    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--space', type=Path, default=Path(__file__).resolve().parents[1],
                        help='Personal space to check; defaults to this script\'s owner')
    args = parser.parse_args(argv)
    errors = check(args.space)
    if errors:
        print('\n'.join('error: ' + error for error in errors), file=sys.stderr)
        return 1
    print('Visual writing packaging OK: two entry points and shared links within the package.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
