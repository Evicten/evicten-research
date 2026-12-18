import yt_dlp, json, sys, time, urllib.parse, os
OPTS={'extract_flat':'in_playlist','quiet':True,'skip_download':True,'no_warnings':True}
CACHE='cache.json'
cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def _get(url):
    if url in cache: return cache[url]
    time.sleep(1.5)
    try:
        with yt_dlp.YoutubeDL(OPTS) as y: info=y.extract_info(url,download=False)
    except Exception as e:
        print('ERR',url,str(e)[:200],file=sys.stderr); return None
    out={'title':info.get('title'),'channel':info.get('channel') or info.get('uploader'),'entries':[
        {k:e.get(k) for k in ('id','title','channel','duration','view_count','upload_date','url','ie_key','uploader')} for e in (info.get('entries') or [])]}
    cache[url]=out; json.dump(cache,open(CACHE,'w'))
    return out
def search(q,n=15): return _get(f'ytsearch{n}:{q}')
def playlists(q): return _get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q)+'&sp=EgIQAw%253D%253D')
def playlist(pid): return _get('https://www.youtube.com/playlist?list='+pid)
def fmt(e):
    d=e.get('duration'); return f"{e['id']} {int(d/60) if d else '?':>4}m | {e.get('channel') or e.get('uploader')} | {e['title']}"
if __name__=='__main__':
    mode=sys.argv[1]
    for a in sys.argv[2:]:
        print('###',a)
        r={'s':search,'p':playlists,'l':playlist}[mode](a)
        if not r: continue
        if mode=='l': print('TITLE:',r['title'],'|',r['channel'],len(r['entries']))
        for e in r['entries']:
            if mode=='p': print(' ',e['id'],'|',e.get('title'),'|',e.get('channel') or e.get('uploader'), e.get('url'))
            else: print(' ',fmt(e))
