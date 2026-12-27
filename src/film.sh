#!/bin/bash
# Packs the "One dot" example into one small page. Usage: src/film.sh EXAMPLE_FOLDER
set -e
npx -y esbuild "$1/stage.js" --minify --charset=utf8 > /tmp/stage.min.js 2>/dev/null
python3 - "$1" <<'P'
import sys,re
h=open(sys.argv[1]+'/index.html',encoding='utf8').read(); js=open('/tmp/stage.min.js',encoding='utf8').read()
css="""<meta name="robots" content="noindex"><style>
@font-face{font-family:Archivo;src:url(/fonts/archivo.woff2) format("woff2");font-weight:400 900;font-stretch:62% 125%}
@font-face{font-family:'Martian Mono';src:url(/fonts/mono.woff2) format("woff2");font-weight:400 700}
*{box-sizing:border-box;margin:0;padding:0}html,body{background:#0e1036;overflow:hidden;height:100%}
#stage{font-family:Archivo,sans-serif;-webkit-font-smoothing:antialiased;transform-origin:0 0}#stage .cam{position:absolute;inset:0;transform-origin:50% 50%}
</style>"""
h=h.replace('<link rel="stylesheet" href="base.css">',css)
h=h.replace('<script src="stage.js"></script>','<script>history.replaceState(null,"","?render");'+js+'</script>')
h=h.replace('v.grain(.14);\nv.ready();','v.ready();\nconst fit=()=>{document.getElementById("stage").style.transform="scale("+innerWidth/1920+")"};addEventListener("resize",fit);fit();')
assert 'const fit' in h and 'Archivo' in h
open('docs/play/index.html','w',encoding='utf8').write(h)
P
