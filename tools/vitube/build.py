import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # cache.json and selection.py sit next to this file
cache=json.load(open('cache.json'))
dates=json.load(open('dates.json')) if os.path.exists('dates.json') else {}  # upload dates, from fetch_dates.py
idx={}
for url,r in cache.items():
    for e in r['entries']:
        if e.get('id') and e['id'] not in idx: idx[e['id']]=dict(e, _pl=r.get('channel'))
# videos found by find_talks.py (author searches), used when the cache does not have them
if os.path.exists('candidates.json'):
    for lst in json.load(open('candidates.json')).values():
        for e in lst: idx.setdefault(e['id'], e)
CH={'PLgKuh':'Simons Institute for the Theory of Computing','UCDFmF':'Physics of Learning'}
for url,r in cache.items():
    for k,v in CH.items():
        if k in url:
            for e in r['entries']: idx[e['id']]['channel']=idx[e['id']].get('channel') or v
TOP=[("statphys","Statistical physics of learning"),("highdim","High-dimensional probability & random matrices"),("dltheory","Deep learning theory"),("scaling","Scaling laws & kernels"),("unsup","Unsupervised & generative models"),("interp","Interpretability & alignment"),("mlfound","Machine learning foundations"),("physics","Physics background")]
videos={}; series=[]
def add(vid,speaker,topics,level,date=None):
    assert vid in idx, vid
    assert vid not in videos, ('dup',vid)
    e=idx[vid]; d=e.get('duration')
    if d and d<20*60: print('SHORT',vid,e['title'],d)
    m=re.search(r'\((Sept(?:ember)?\.? \d+,? \d{4})\)',e['title'])
    videos[vid]=dict(id=vid,title=e['title'],channel=e.get('channel') or e.get('uploader') or e.get('_pl'),duration=int(d) if d else None,
        date=date or dates.get(vid) or e.get('upload_date'),speaker=speaker,topics=topics,level=level)
def ser(sid,title,topic,kind,items,school=None):
    ids=[]
    for it in items:
        add(*it); ids.append(it[0])
    series.append(dict(id=sid,title=title,topic=topic,kind=kind,videos=ids,**({'school':school} if school else {})))
exec(open('selection.py').read())
for v in videos.values():
    for t in v['topics']: assert t in dict(TOP),v
out=dict(generated=__import__('datetime').date.today().isoformat(),topics=[dict(id=a,name=b) for a,b in TOP],series=series,videos=list(videos.values()))
json.dump(out,open(os.path.join('..', '..', 'data', 'vitube.json'),'w'),ensure_ascii=False,indent=1)
print(len(videos),'videos')
