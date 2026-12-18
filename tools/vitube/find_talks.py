"""Search YouTube for talks and courses by the authors in data/authors.json.
Writes candidates.json: author id -> list of videos whose title (or channel) names the author.
Searches slowly and retries, because YouTube returns empty results when it is asked too often.
Usage: python3 find_talks.py [author ids...]   (default: everyone except those in SKIP)"""
import json, os, sys, time, unicodedata, yt_dlp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'lecun'}
A = json.load(open('../../data/authors.json'))['authors']
ids = sys.argv[1:] or [a['id'] for a in A if a['id'] not in SKIP]
out = json.load(open('candidates.json')) if os.path.exists('candidates.json') else {}
fold = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
def search(q, n=40):
    for t in range(4):
        try:
            with yt_dlp.YoutubeDL({'extract_flat': 'in_playlist', 'quiet': True, 'no_warnings': True}) as y:
                es = y.extract_info(f'ytsearch{n}:{q}', download=False).get('entries') or []
            if es: return es
        except Exception as e: print('err', str(e)[:80], file=sys.stderr)
        time.sleep(60 * (t + 1))
    return []
for aid in ids:
    if aid in out: continue
    a = next(x for x in A if x['id'] == aid)
    names = a.get('match') or [a['name']]
    last = fold(a['name'].split()[-1]); firsts = {fold(n.split()[0]) for n in names}
    found = {}
    for qi, q in enumerate([a['name'], a['name'] + ' lecture']):
        for rank, e in enumerate(search(q)):
            t = fold(e.get('title')); c = fold(e.get('channel') or e.get('uploader'))
            named = last in t and (any(f in t for f in firsts) or len(last) > 6) or (last in c and any(f in c for f in firsts))
            d = e.get('duration') or 0
            # keep videos that name the person, and unnamed ones from the top results for the plain name (checked by hand later)
            if d >= 20 * 60 and e['id'] not in found and (named or (qi == 0 and rank < 15)):
                found[e['id']] = {k: e.get(k) for k in ('id', 'title', 'duration')} | {'channel': e.get('channel') or e.get('uploader'), 'named': bool(named)}
        time.sleep(15)
    out[aid] = list(found.values())
    json.dump(out, open('candidates.json', 'w'), ensure_ascii=False, indent=0)
    print(aid, len(found), flush=True)
