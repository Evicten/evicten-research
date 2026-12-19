"""Fetch the latest posts of the blogs listed under "follow" in data/library.json.
Writes data/blogfeed.json: blog id -> list of {title, url, date (YYYY-MM-DD)}, newest first.
Uses only the Python standard library, so it runs in the nightly GitHub Action.
Usage: python3 tools/blog_fetch.py"""
import json, os, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ATOM = '{http://www.w3.org/2005/Atom}'
KEEP = 10  # posts kept per blog


def text(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None:
            return (x.text or '').strip() or x.get('href', '')
    return ''


def day(s):
    """Turn an RSS or Atom date into YYYY-MM-DD ('' if it can't be read)."""
    if not s:
        return ''
    try:
        return parsedate_to_datetime(s).astimezone(timezone.utc).strftime('%Y-%m-%d')
    except Exception:
        pass
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00')).strftime('%Y-%m-%d')
    except Exception:
        return s[:10]


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (research site feed reader)',
                                               'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, */*'})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    posts = []
    for it in root.iter('item'):  # RSS
        posts.append(dict(title=text(it, 'title'), url=text(it, 'link'), date=day(text(it, 'pubDate'))))
    for it in root.iter(ATOM + 'entry'):  # Atom
        link = next((l.get('href') for l in it.findall(ATOM + 'link') if l.get('rel', 'alternate') == 'alternate'), '')
        posts.append(dict(title=text(it, ATOM + 'title'), url=link, date=day(text(it, ATOM + 'published', ATOM + 'updated'))))
    posts = [p for p in posts if p['title'] and p['url']]
    posts.sort(key=lambda p: p['date'], reverse=True)
    return posts[:KEEP]


lib = json.load(open('data/library.json'))
old = json.load(open('data/blogfeed.json')) if os.path.exists('data/blogfeed.json') else {}
out = {}
for b in lib.get('follow', []):
    try:
        out[b['id']] = fetch(b['feed'])
        print(b['id'], len(out[b['id']]), 'posts')
    except Exception as e:  # keep the old posts if a blog is down tonight
        out[b['id']] = old.get(b['id'], [])
        print(b['id'], 'failed:', e, file=sys.stderr)
if out != old:
    json.dump(out, open('data/blogfeed.json', 'w'), ensure_ascii=False, indent=1)
