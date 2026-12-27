#!/bin/bash
# Packs the "One dot" example into src/film.html, which build.py puts in the home page.
# Usage: src/film.sh EXAMPLE_FOLDER
set -e
npx -y esbuild "$1/stage.js" --minify --charset=utf8 > /tmp/stage.min.js 2>/dev/null
python3 - "$1" <<'P'
import sys,re
h=open(sys.argv[1]+'/index.html',encoding='utf8').read(); js=open('/tmp/stage.min.js',encoding='utf8').read()
def r(s,a,b,n=1):
    assert s.count(a)>=1,a; return s.replace(a,b)
css=re.search(r'<style>(.*?)</style>',h,re.S)[1]; css=re.sub(r'\s*:root \{.*?\}|\s*#stage \{.*?\}','',css)
css=re.sub(r'\s+',' ',css)
html=re.search(r'(<div id="stage">.*?</div>)\s*<script',h,re.S)[1]; html=re.sub(r'\s*\n\s*','',html)
html=r(html,"'Martian Mono'","ui-monospace,Menlo,monospace")
film=h[h.index('const v = Stage.video'):h.rindex('</script>')]
# The web version: no grain, no player, and nothing repainted that has not changed.
film=r(film,'v.grain(.14);\n','')
js=r(js,'Array.from(document.images)','[]'); js=re.sub(r'/\[\?&\]render/\.test\(location\.search\)','!0',js); assert '&]render' not in js
film=r(film,"const p = E('inOutSine')(clamp((t - 2.7) / 1.5, 0, 1)), q = E('inOutSine')(clamp((t - 4.1) / 1.5, 0, 1)), c = k","const u = Math.round(t * 15) / 15; if (u === s.u) return; s.u = u; t = u; const p = E('inOutSine')(clamp((t - 2.7) / 1.5, 0, 1)), q = E('inOutSine')(clamp((t - 4.1) / 1.5, 0, 1)), c = k")
film=r(film,"s.$$('.house').forEach(e => e.setAttribute('fill', c('house')))","s.$('#town').setAttribute('fill', c('house'))")
film=r(film,"s.$$('.tree').forEach(e => e.setAttribute('fill', c('tree')))","s.$('#trees').setAttribute('fill', c('tree'))")
film=re.sub(r'^\s*//.*\n','',film,flags=re.M)
open('/tmp/film.js','w',encoding='utf8').write(film)
import subprocess
film=subprocess.run(['npx','-y','esbuild','/tmp/film.js','--minify','--charset=utf8'],capture_output=True,text=True,check=True).stdout
open('src/film.html','w',encoding='utf8').write(f'<style>#stage{{{css}}}</style>{html}\n<!--js-->{js}\n{{{film}}}')
P
