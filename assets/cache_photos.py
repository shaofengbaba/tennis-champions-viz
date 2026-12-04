"""Run from project root: python3 assets/cache_photos.py
Caches openly licensed originals, then swaps the matching URL in index.html.
On a failed download, retains the online URL and the site's fallback.
"""
from pathlib import Path
import json,urllib.request,html,time
base=Path(__file__).resolve().parent.parent
manifest=json.loads((base/'assets/photos.json').read_text())
index=base/'index.html'; text=index.read_text(); ok=[]; failed=[]
for key,d in manifest.items():
    target=base/d['local']
    try:
        if not target.exists():
            # Prefer the specified preview; fall back to the original if needed.
            for url in dict.fromkeys((d['remote'],d['original'])):
                try:
                    req=urllib.request.Request(url,headers={'User-Agent':'TennisArchiveEducationalProject/1.0 (NYU Shanghai course website)'})
                    with urllib.request.urlopen(req,timeout=25) as resp:
                        if not resp.headers.get('Content-Type','').startswith('image/'):raise ValueError('Non-image response')
                        content=resp.read(30_000_001)
                        if len(content)>30_000_000:raise ValueError('Image too large')
                    target.write_bytes(content);break
                except Exception as exc: last=exc
            if not target.exists():raise last
        text=text.replace(html.escape(d['remote'],quote=True),d['local'])
        # The older hero image used an unescaped canonical filename.
        if key=='wb':text=text.replace('https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/Wimbledon_final_2019.png/1280px-Wimbledon_final_2019.png',d['local'])
        ok.append(key)
    except Exception as exc:failed.append(key);print('Not cached:',key,exc)
    time.sleep(.5)
index.write_text(text)
print('Cached:',', '.join(ok) or 'none');print('Remote/fallback:',', '.join(failed) or 'none')
