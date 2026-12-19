"""產生 itch.io 上架用的兩個壓縮檔：試玩版（第 1–5 章）與完整版。

用法：python build.py [完整版的 itch.io 網址]
輸出：dist/WitherGarden_demo.zip、dist/WitherGarden_full.zip
"""
import os, shutil, sys, zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
FILES = ['index.html', 'manifest.webmanifest', 'sw.js']
buy_url = sys.argv[1] if len(sys.argv) > 1 else ''

src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
key = "const EDITION='full',BUY_URL='';"
assert key in src, '找不到 EDITION 設定'

shutil.rmtree(DIST, ignore_errors=True)
for ed in ('demo', 'full'):
    out = os.path.join(DIST, ed)
    os.makedirs(out)
    html = src.replace(key, f"const EDITION='{ed}',BUY_URL='{buy_url}';").replace('const ALLOW_TEST=true;', 'const ALLOW_TEST=false;')
    assert 'const ALLOW_TEST=false;' in html, '找不到測試模式開關'
    if ed == 'demo':
        html = html.replace('id="verTag" style="opacity:.7">', 'id="verTag" style="opacity:.7">試玩版 ')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
    for f in FILES[1:]:
        shutil.copy(os.path.join(ROOT, f), out)
    shutil.copytree(os.path.join(ROOT, 'icons'), os.path.join(out, 'icons'))
    zpath = os.path.join(DIST, f'WitherGarden_{ed}.zip')
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for base, _, names in os.walk(out):
            for n in names:
                full = os.path.join(base, n)
                z.write(full, os.path.relpath(full, out))
    print(ed, '→', zpath, os.path.getsize(zpath) // 1024, 'KB')
