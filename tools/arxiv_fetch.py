#!/usr/bin/env python3
"""Fetch recent arXiv papers by the authors in data/authors.json and save them in data/arxiv.json.

Run by .github/workflows/nightly.yml every night, or by hand:
    python3 tools/arxiv_fetch.py            # all authors
    python3 tools/arxiv_fetch.py krzakala   # only these author ids

arXiv asks API users to wait 3 seconds between requests, so a full run takes a few minutes.
Papers older than KEEP_DAYS (by first submission date) are dropped from the file.
"""
import json, sys, time, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHORS = ROOT / 'data' / 'authors.json'
OUT = ROOT / 'data' / 'arxiv.json'
KEEP_DAYS = 240
PER_AUTHOR = 50
NS = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}


def fold(s):
    """Lower case, no accents, no dots or extra spaces: 'Lenka Zdeborová' -> 'lenka zdeborova'."""
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(s.lower().replace('.', ' ').replace('-', ' ').split())


def same_person(name, author):
    """True if an arXiv author name (e.g. 'L. Zdeborová') is this author.
    The last names must agree, and the first names must agree or one must be the other's initial."""
    spellings = author.get('match') or [author['name']]
    a = fold(name).split()
    if not a:
        return False
    for sp in spellings:
        b = fold(sp).split()
        if a[-1] != b[-1]:
            continue
        fa, fb = a[0], b[0]
        if fa == fb or (len(fa) == 1 and fb.startswith(fa)) or (len(fb) == 1 and fa.startswith(fb)):
            return True
    return False


def query(author):
    q = 'au:"%s"' % fold(author['name'])
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({
        'search_query': q, 'sortBy': 'submittedDate', 'sortOrder': 'descending', 'max_results': PER_AUTHOR})
    req = urllib.request.Request(url, headers={'User-Agent': 'research-desk-arxiv-fetch/1.0'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # arXiv answers 429 or 503 when it is busy: wait longer each time and try again
            print(f'  retry {author["id"]}: {e}', file=sys.stderr)
            time.sleep(20 * (attempt + 1))
    return None


def parse(xml, author):
    out = []
    root = ET.fromstring(xml)
    for e in root.findall('a:entry', NS):
        names = [a.findtext('a:name', '', NS).strip() for a in e.findall('a:author', NS)]
        if not any(same_person(n, author) for n in names):
            continue  # someone else with a similar name
        aid = e.findtext('a:id', '', NS).rsplit('/abs/', 1)[-1]
        base, _, ver = aid.rpartition('v')
        if not base or not ver.isdigit():
            base = aid
        out.append({
            'id': base,
            'title': ' '.join(e.findtext('a:title', '', NS).split()),
            'authors': names,
            'abstract': ' '.join(e.findtext('a:summary', '', NS).split()),
            'published': e.findtext('a:published', '', NS)[:10],
            'updated': e.findtext('a:updated', '', NS)[:10],
            'primary': (e.find('arxiv:primary_category', NS).get('term') if e.find('arxiv:primary_category', NS) is not None else ''),
            'cats': [c.get('term') for c in e.findall('a:category', NS)],
        })
    return out


def main():
    cfg = json.loads(AUTHORS.read_text())
    only = set(sys.argv[1:])
    authors = [a for a in cfg['authors'] if not only or a['id'] in only]
    old = json.loads(OUT.read_text()) if OUT.exists() else {'papers': []}
    papers = {p['id']: p for p in old.get('papers', [])}
    today = datetime.now(timezone.utc).date().isoformat()
    cutoff = (datetime.now(timezone.utc) - timedelta(days=KEEP_DAYS)).date().isoformat()
    failed = []
    for i, a in enumerate(authors):
        if i:
            time.sleep(3.1)
        xml = query(a)
        if xml is None:
            failed.append(a['id'])
            continue
        found = parse(xml, a)
        new = 0
        for p in found:
            if p['published'] < cutoff:
                continue
            cur = papers.get(p['id'])
            if cur:
                cur.update({k: p[k] for k in ('title', 'authors', 'abstract', 'updated', 'primary', 'cats')})
                if a['id'] not in cur['by']:
                    cur['by'].append(a['id'])
            else:
                papers[p['id']] = {**p, 'by': [a['id']], 'seen': today}
                new += 1
        print(f'{a["name"]}: {len(found)} matching, {new} new')
    # forget authors that were removed from data/authors.json, and papers that no current author wrote
    current = {a['id'] for a in cfg['authors']}
    for p in papers.values():
        p['by'] = [b for b in p['by'] if b in current]
    keep = [p for p in papers.values() if p['published'] >= cutoff and p['by']]
    keep.sort(key=lambda p: (p['published'], p['id']), reverse=True)
    OUT.write_text(json.dumps({'updated': today, 'failed': failed, 'papers': keep}, ensure_ascii=False, indent=0) + '\n')
    print(f'{len(keep)} papers saved to {OUT.relative_to(ROOT)}' + (f'; failed: {", ".join(failed)}' if failed else ''))


if __name__ == '__main__':
    main()
