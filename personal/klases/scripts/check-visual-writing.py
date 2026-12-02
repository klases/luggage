#!/usr/bin/env python3
"""Check shared-copy equality and local resource links, not writing quality or host activation."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


SKILLS = ('visual-markdown-writing', 'visual-html-reports')
REFERENCE = Path('references/principles.md')
SOURCE = Path('writing/visual-writing-principles.md')
LINK = re.compile(r'\[[^\]\n]*\]\(([^)\s]+)\)')
DESCRIPTION_MAX = 1024  # Agent Skills spec limit; room for "Use when ..." trigger phrases.


def check(space):
    """Return packaging errors without changing any files or following escaped resources."""
    space = Path(space).resolve()
    errors = []
    source = space / SOURCE
    try:
        canonical = source.read_bytes()
    except OSError as exc:
        return [f'{SOURCE}: cannot read shared source ({exc.__class__.__name__})']
    if not canonical.strip():
        errors.append(f'{SOURCE}: shared source is empty')

    for name in SKILLS:
        bundle = space / 'skills' / name
        entry = bundle / 'SKILL.md'
        copy = bundle / REFERENCE
        try:
            if copy.read_bytes() != canonical:
                errors.append(f'{name}: shared reference differs from maintained source')
        except OSError as exc:
            errors.append(f'{name}: cannot read shared reference ({exc.__class__.__name__})')
        try:
            text = entry.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            errors.append(f'{name}: cannot read SKILL.md ({exc.__class__.__name__})')
            continue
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
        if '(references/principles.md)' not in text:
            errors.append(f'{name}: entry point does not link its shared reference')
        # Only inspect prose links; code examples can contain illustrative Markdown paths.
        for path, content in [(entry, text), (copy, canonical.decode('utf-8'))]:
            prose = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', content, flags=re.M | re.S)
            for destination in LINK.findall(prose):
                url = urlsplit(destination)
                if url.scheme in {'http', 'https', 'mailto'} or not url.path:
                    continue
                resolved = (path.parent / unquote(url.path)).resolve()
                if not resolved.is_relative_to(bundle.resolve()):
                    errors.append(f'{name}: resource escapes installed bundle: {destination}')
                elif not resolved.is_file():
                    errors.append(f'{name}: missing local resource: {destination}')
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
    print('Visual writing packaging OK: two entry points, matching shared copies, local resources.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
