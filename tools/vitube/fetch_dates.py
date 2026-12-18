"""Look up each video's YouTube upload date and keep it in dates.json (id -> YYYYMMDD).
Run it after changing selection.py; it only asks YouTube about videos that have no date yet."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open('../../data/vitube.json'))
dates = json.load(open('dates.json')) if os.path.exists('dates.json') else {}
todo = [v['id'] for v in cat['videos'] if v['id'] not in dates]
def one(vid):
    try:
        with yt_dlp.YoutubeDL({'quiet': True, 'skip_download': True, 'no_warnings': True}) as y:
            return vid, y.extract_info('https://www.youtube.com/watch?v=' + vid, download=False, process=False).get('upload_date')
    except Exception as e:
        print('fail', vid, str(e)[:80], file=sys.stderr); return vid, None
with ThreadPoolExecutor(2) as ex:
    for i, (vid, d) in enumerate(ex.map(one, todo)):
        if d: dates[vid] = d
        if i % 20 == 0: json.dump(dates, open('dates.json', 'w'), indent=0, sort_keys=True); print(i, len(todo), flush=True)
json.dump(dates, open('dates.json', 'w'), indent=0, sort_keys=True)
print('done', len(dates), 'of', len(cat['videos']))
