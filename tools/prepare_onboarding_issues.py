#!/usr/bin/env python3
"""Prepare local issue-body drafts from the sibling studio wiki. No API calls."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote, urlsplit


LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^\s)]+)\)')


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def issue_url(value: object, name: str) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f'{name} must be a canonical issue URL or null')
    parsed = urlsplit(value)
    if (parsed.scheme != 'https' or not parsed.netloc or parsed.query or parsed.fragment
            or not re.fullmatch(r'/[^/]+/[^/]+/issues/[1-9][0-9]*', parsed.path)):
        raise ValueError(f'{name} must be an HTTPS issue URL ending in /issues/NUMBER')
    return value


def inside(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or '\\' in relative:
        raise ValueError(f'Expected a relative wiki path: {relative!r}')
    candidate = (root / relative).resolve()
    if not candidate.is_relative_to(root.resolve()):
        raise ValueError(f'Wiki path escapes its source directory: {relative}')
    return candidate


def build(wiki: Path, config_path: Path) -> dict[str, bytes]:
    config = json.loads(config_path.read_text(encoding='utf-8'))
    if config.get('schema_version') != 1:
        raise ValueError('Unsupported onboarding config schema_version')
    base = config['wiki_base_url'].rstrip('/')
    parsed = urlsplit(base)
    if parsed.scheme != 'https' or not parsed.netloc or not parsed.path.endswith('/wiki') or parsed.query or parsed.fragment:
        raise ValueError('wiki_base_url must be an HTTPS wiki root')
    hub = dict(config['hub'])
    guides = sorted(config['guides'], key=lambda g: g['order'])
    if not guides or not all(isinstance(g['order'], int) and g['order'] > 0 for g in guides):
        raise ValueError('Guide orders must be positive integers')
    if len({g['order'] for g in guides}) != len(guides):
        raise ValueError('Guide publication orders must be unique')
    records = [hub, *guides]
    ids = [r['stable_id'] for r in records]
    if len(set(ids)) != len(ids) or not all(isinstance(i, str) and re.fullmatch(r'[A-Z][A-Z0-9-]+', i) for i in ids):
        raise ValueError('Stable IDs must be unique uppercase identifiers')
    sources = [r['source'] for r in records]
    if len(set(sources)) != len(sources):
        raise ValueError('Each guide must have a unique wiki source')
    for r in records:
        path = inside(wiki, r['source'])
        if path.suffix != '.md' or not path.is_file():
            raise ValueError(f'Missing Markdown wiki source: {r["source"]}')
        r['issue_url'] = issue_url(r.get('issue_url'), r['stable_id'] + '.issue_url')
    issue_values = [r['issue_url'] for r in records if r['issue_url']]
    if len(set(issue_values)) != len(issue_values):
        raise ValueError('Canonical issue URLs must be unique across records')
    parent = issue_url(hub.get('parent_issue_url'), 'hub.parent_issue_url')
    if parent and parent in issue_values:
        raise ValueError('The hub parent must be outside the training records')

    pages = {p.stem.casefold(): p for p in wiki.glob('*.md')}
    mapped = {Path(r['source']).stem.casefold(): r for r in records}

    def rewrite(match: re.Match[str]) -> str:
        image, label, raw = match.groups()
        uri = urlsplit(raw)
        if uri.scheme or uri.netloc or raw.startswith('#'):
            return match.group(0)
        path = unquote(uri.path)
        candidate = inside(wiki, path)
        if not image and (candidate.suffix in ('', '.md')):
            key = candidate.stem.casefold()
            source = pages.get(key)
            if source is None:
                raise ValueError(f'Unresolved wiki page link: {raw}')
            record = mapped.get(key)
            target = record['issue_url'] if record and record['issue_url'] else base + '/' + quote(source.stem, safe='-')
        else:
            if not candidate.is_file():
                raise ValueError(f'Unresolved local asset link: {raw}')
            target = base + '/' + quote(candidate.relative_to(wiki.resolve()).as_posix(), safe='/-')
        if uri.query:
            target += '?' + uri.query
        if uri.fragment:
            # Issue-body headings use GitHub's user-content anchor namespace.
            fragment = uri.fragment
            if '/issues/' in target and not fragment.startswith('user-content-'):
                fragment = 'user-content-' + fragment
            target += '#' + fragment
        return f'{image}[{label}]({target})'

    expected: dict[str, bytes] = {}
    manifest = {'schema_version': 1, 'purpose': 'local initial issue seeding',
                'edit_authority': 'wiki until canonical issue adoption', 'records': []}
    for index, record in enumerate(records):
        path = inside(wiki, record['source'])
        raw = path.read_bytes()
        text = raw.decode('utf-8-sig')
        heading = re.search(r'^# (.+)$', text, re.MULTILINE)
        if heading is None:
            raise ValueError(f'Missing document title: {record["source"]}')
        title = record.get('title', heading.group(1).strip())
        proposed_parent = parent if index == 0 else hub['issue_url']
        parent_text = proposed_parent or ('PENDING — real mission-owned Production Plan URL' if index == 0 else 'PENDING — real Studio Training Hub URL')
        preamble = f'''<!-- Generated from the studio wiki. Edit the source and regenerate during initial seeding. -->
**Record class:** Document  
**Document kind:** Training Guide  
**Stable ID:** {record['stable_id']}  
**Document state:** Draft until reviewed  
**Proposed true parent:** {parent_text}  
**Canonical issue:** {record['issue_url'] or 'PENDING — record the actual URL after creation'}  
**Native parent verification:** Pending manual check; generation does not establish a relationship.  
**Source:** {base}/{quote(path.stem, safe='-')}  
**Source SHA256:** `{digest(raw)}`

'''
        if index == 0:
            preamble += '**Parent contribution:** Enable consistent onboarding, traceable work selection, and accepted delivery for the applicable Mission. Review this rationale against the actual parent before accepting the hub.\n\n'
        body = preamble + LINK.sub(rewrite, text).rstrip() + '\n'
        filename = hub.get('body_file', '00_Studio_Training_Hub.md') if index == 0 else f'{record["order"]:02d}_{path.stem}.md'
        if not isinstance(filename, str) or not re.fullmatch(r'[A-Za-z0-9_-]+\.md', filename):
            raise ValueError('Body filenames must be simple Markdown basenames')
        if filename in expected:
            raise ValueError('Generated body filenames must be unique')
        expected[filename] = body.encode('utf-8')
        manifest['records'].append({'stable_id': record['stable_id'], 'title': title,
            'publication_order': 0 if index == 0 else record['order'], 'source': record['source'],
            'source_sha256': digest(raw), 'body_file': filename,
            'body_sha256': digest(expected[filename]), 'issue_url': record['issue_url'],
            'proposed_parent_issue_url': proposed_parent, 'native_parent_verified': False,
            'relationship_configuration': 'pending URL' if proposed_parent is None else 'URL recorded; native relationship unverified'})
    expected['manifest.json'] = (json.dumps(manifest, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
    return expected


def main() -> int:
    repo = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wiki', type=Path, default=repo.parent / 'Doers-of-Stuff.wiki')
    parser.add_argument('--config', type=Path, default=repo / 'config/onboarding.json')
    parser.add_argument('--output', type=Path, default=repo / '.local-output/onboarding-issues')
    parser.add_argument('--check', action='store_true', help='Check freshness without writing any files')
    args = parser.parse_args()
    try:
        wiki = args.wiki.resolve()
        if not wiki.is_dir():
            raise ValueError(f'Wiki directory not found: {wiki}')
        expected = build(wiki, args.config.resolve())
        output = args.output.resolve()
        # Keep internal content out of tracked public/common paths by construction.
        allowed = (repo / '.local-output').resolve()
        if not output.is_relative_to(allowed) or output == allowed:
            raise ValueError('Output must be a subdirectory of this repository\'s .local-output directory')
        if args.check:
            stale = [name for name, data in expected.items() if not (output / name).is_file() or (output / name).read_bytes() != data]
            extras = sorted(p.name for p in output.glob('*.md') if p.name not in expected)
            if stale or extras:
                raise ValueError('Generated output needs attention: ' + ', '.join(stale + extras))
            print(f'Checked {len(expected)-1} issue bodies and their source manifest; output is current.')
        else:
            output.mkdir(parents=True, exist_ok=True)
            for name, data in expected.items():
                (output / name).write_bytes(data)
            print(f'Prepared {len(expected)-1} local issue bodies and manifest in {output}')
            print('No GitHub changes made. Verify destination visibility, actual parent chains, and reviewer decisions before adoption.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
