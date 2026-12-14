"""Check this profile's inline Markdown and HTML references.

Offline by default. Use --headings to verify project links on GitHub.
"""

import argparse
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
INLINE_START = re.compile(r'(!?)\[[^\]\n]*\]\(')
SVG = '{http://www.w3.org/2000/svg}'


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.errors = []
        self.headings = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'anchor' in (attrs.get('class') or '').split():
            target = attrs.get('href') or ''
            if target.startswith('#') and attrs.get('id') in (target[1:], 'user-content-' + target[1:]):
                self.headings.add(target[1:])
        if tag == 'img' and not (attrs.get('alt') or '').strip():
            self.errors.append('HTML image needs nonempty alt text')
        for key in ('href', 'src'):
            if attrs.get(key):
                self.items.append((attrs[key], tag == 'img' and key == 'src'))
        if attrs.get('srcset'):
            for candidate in attrs['srcset'].split(','):
                parts = candidate.split()
                if parts:
                    self.items.append((parts[0], True))

    handle_startendtag = handle_starttag


def inline_references(text):
    """Read simple-label inline links, including balanced/angle destinations.

    This is a profile lint rule, not a Markdown renderer: reference-style links,
    autolinks and code-block interpretation are outside its declared syntax.
    """
    for match in INLINE_START.finditer(text):
        pos = match.end()
        while pos < len(text) and text[pos].isspace():
            pos += 1
        start = pos
        if pos < len(text) and text[pos] == '<':
            close = text.find('>', pos + 1)
            if close < 0 or '\n' in text[pos:close]:
                raise ValueError('unterminated angle link destination')
            destination, pos = text[pos + 1:close], close + 1
        else:
            depth = 0
            while pos < len(text):
                char = text[pos]
                if char == '\\':
                    pos += 2
                    continue
                if (char.isspace() or char == ')') and depth == 0:
                    break
                if char == '(':
                    depth += 1
                elif char == ')':
                    depth -= 1
                pos += 1
            destination = text[start:pos]
        whitespace = pos < len(text) and text[pos].isspace()
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos < len(text) and text[pos] in ('"', "'", '('):
            if not whitespace:
                raise ValueError('inline link title needs separating whitespace')
            closer = ')' if text[pos] == '(' else text[pos]
            pos += 1
            while pos < len(text) and text[pos] != closer:
                pos += 2 if text[pos] == '\\' else 1
            if pos == len(text):
                raise ValueError('unterminated inline link title')
            pos += 1
            while pos < len(text) and text[pos].isspace():
                pos += 1
        if pos >= len(text) or text[pos] != ')':
            raise ValueError('unterminated or unsupported inline link')
        destination = unescape(re.sub(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]\\^_`{|}~])', r'\1', destination))
        yield destination, bool(match.group(1))


def references(text):
    parser = References()
    parser.feed(text)
    parser.close()
    parser.items.extend(inline_references(text))
    return parser.items, parser.errors


def local_file(root, document, target):
    """Resolve within this repository; do not read an escaping symlink target."""
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        raise ValueError('expected repository-relative file')
    path = unquote(parsed.path)
    if not path or path.startswith('/') or '\\' in path:
        raise ValueError('expected repository-relative file')
    result = document.parent.joinpath(path).resolve()
    if not result.is_relative_to(root):
        raise ValueError('reference escapes repository')
    if not result.is_file():
        raise ValueError('referenced file is missing')
    return result


def immutable_source(url):
    parsed = urlsplit(url)
    parts = parsed.path.strip('/').split('/')
    if parsed.hostname == 'github.com' and len(parts) >= 3 and parts[2] in ('blob', 'raw'):
        return len(parts) >= 5 and re.fullmatch('[0-9a-fA-F]{40}', parts[3]) is not None
    if parsed.hostname == 'raw.githubusercontent.com':
        return len(parts) >= 4 and re.fullmatch('[0-9a-fA-F]{40}', parts[2]) is not None
    return True


def check_svg(path):
    root = ET.parse(path).getroot()
    if root.tag != SVG + 'svg':
        raise ValueError('root must be an SVG element')
    ids = {}
    for node in root.iter():
        key = node.get('id')
        if key:
            if key in ids:
                raise ValueError('duplicate SVG id: ' + key)
            ids[key] = node
    required = []
    for tag in ('title', 'desc'):
        node = root.find(SVG + tag)
        if node is None or not ''.join(node.itertext()).strip() or not node.get('id'):
            raise ValueError('SVG needs a nonempty root ' + tag + ' with id')
        required.append(node.get('id'))
    labels = root.get('aria-labelledby', '').split()
    if root.get('role') != 'img' or not set(required).issubset(labels):
        raise ValueError('SVG image label must include title and description')
    if any(key not in ids for key in labels):
        raise ValueError('SVG label references a missing id')


def check_directory(text):
    """The directory uses simple headings and one owned repository per bullet."""
    headings = re.findall(r'^#{1,2} ([A-Za-z ]+)$', text, re.MULTILINE)
    sections = [title.lower().replace(' ', '-') for title in headings]
    if not sections or len(set(sections)) != len(sections):
        raise ValueError('directory headings must be distinct')
    destinations = {}
    for line in text.splitlines():
        # Refuse alternate list syntax instead of silently dropping a project.
        if not re.match(r'\s*(?:[-*+]|\d+[.)])\s', line) and 'github.com/nazeeh111/' not in line:
            continue
        match = re.fullmatch(
            r'- \[[^]]+\]\(https://github\.com/nazeeh111/([A-Za-z0-9_.-]+)'
            r'#([A-Za-z0-9_-]+)\) — .+', line)
        if not match or match[1] in ('.', '..'):
            raise ValueError('expected a project row starting with "- " and including its example link and task')
        repo = match[1].lower()
        if repo in destinations:
            raise ValueError('duplicate project destination: ' + repo)
        destinations[repo] = match.groups()
    if not destinations:
        raise ValueError('empty directory')
    jumps = [url[1:] for url, _ in inline_references(text) if url.startswith('#')]
    if jumps != sections[1:] + sections[:1]:
        raise ValueError('directory navigation does not match its headings')
    return destinations


def check_headings(root, selection):
    """Compare to GitHub's actual permalinks. A missing response is inconclusive."""
    entries = check_directory((root / 'PROJECTS.md').read_text(encoding='utf-8'))
    if selection != '*':
        if selection.lower() not in entries:
            print(f'Unknown repository {selection!r}. Use the name from the project URL.', file=sys.stderr)
            return 2
        entries = {selection.lower(): entries[selection.lower()]}
    missing = 0
    if len(entries) > 1:
        print(f'Checking {len(entries)} preferred READMEs one at a time…', flush=True)
    for repo, heading in entries.values():
        try:
            result = subprocess.run(
                ['gh', 'api', '--hostname', 'github.com', '-H', 'Accept: application/vnd.github.html+json',
                 f'repos/nazeeh111/{repo}/readme'],
                check=True, stdout=subprocess.PIPE, encoding='utf-8', timeout=30)
        except (OSError, subprocess.SubprocessError, UnicodeError) as exc:
            print(f'{repo} unchecked. Check GitHub CLI access and retry. {exc}', file=sys.stderr)
            return 2
        doc = References()
        doc.feed(result.stdout)
        doc.close()
        if not doc.headings:
            print(f'{repo} unchecked. No GitHub heading permalinks in the response.', file=sys.stderr)
            return 2
        if heading not in doc.headings:
            missing += 1
            print(f'PROJECTS.md links to missing heading {repo}#{heading}', file=sys.stderr)
    print(f'{len(entries) - missing}/{len(entries)} directory headings found on GitHub.')
    return int(bool(missing))


def check(root=ROOT):
    root = root.resolve()
    errors = []
    images = set()
    visited = set()
    pending = [root / 'README.md', root / 'START_HERE.md', root / 'PROJECTS.md']
    try:
        mapping = json.loads((root / 'profile-assets.json').read_text(encoding='utf-8'))
        if set(mapping) != {'version', 'images'} or type(mapping['version']) is not int or mapping['version'] != 1:
            raise ValueError('expected asset-map version1')
        mapping = mapping['images']
        if not isinstance(mapping, dict) or not mapping:
            raise ValueError('asset map must be a nonempty object')
        for image, provenance in mapping.items():
            if not isinstance(provenance, str):
                raise ValueError('provenance path must be a string')
            source = local_file(root, root / 'README.md', image)
            note = local_file(root, root / 'README.md', provenance)
            if note.suffix != '.md':
                raise ValueError('provenance must be Markdown')
            text = note.read_text(encoding='utf-8')
            if source.name not in text:
                raise ValueError('provenance must identify image: ' + image)
            refs, _ = references(text)
            if not any(urlsplit(url).hostname == 'github.com' and '/blob/' in urlsplit(url).path
                       and immutable_source(url) for url, _ in refs):
                raise ValueError('provenance needs a fixed-revision source citation: ' + provenance)
            pending.append(note)
    except (OSError, ValueError, TypeError) as exc:
        return ['profile-assets.json: ' + str(exc)]
    while pending:
        document = pending.pop()
        if document in visited:
            continue
        visited.add(document)
        try:
            text = document.read_text(encoding='utf-8')
            if document.name == 'PROJECTS.md':
                check_directory(text)
            refs, markup_errors = references(text)
            errors.extend(f'{document.relative_to(root)}: {e}' for e in markup_errors)
            for url, image in refs:
                parsed = urlsplit(url)
                if parsed.scheme or parsed.netloc:
                    if image:
                        raise ValueError('profile images must be local and mapped: ' + url)
                    if not immutable_source(url):
                        raise ValueError('source citation needs a full40hex commit: ' + url)
                elif parsed.path:
                    path = local_file(root, document, url)
                    if image:
                        images.add(path.relative_to(root).as_posix())
                    elif path.suffix == '.md':
                        pending.append(path)
        except (OSError, ValueError) as exc:
            errors.append(f'{document.relative_to(root)}: {exc}')
    if images != set(mapping):
        errors.append('image/provenance map differs from rendered images: missing=' +
                      repr(sorted(images - set(mapping))) + ', unused=' + repr(sorted(set(mapping) - images)))
    for image in sorted(images):
        if image.endswith('.svg'):
            try:
                check_svg(root / image)
            except (OSError, ValueError, ET.ParseError) as exc:
                errors.append(image + ': ' + str(exc))
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='profile checkout to check')
    parser.add_argument('--headings', nargs='?', const='*', metavar='REPO',
                        help='also check rendered README headings using gh, for one repository or all')
    args = parser.parse_args(argv)
    errors = check(args.root)
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print('Profile integrity passed (offline structure and source-link syntax only).')
        if args.headings is not None:
            return check_headings(args.root, args.headings)
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
