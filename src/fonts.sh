#!/bin/bash
# Makes the two small web fonts. Usage: src/fonts.sh FONT_FOLDER
U="U+0020-007E,U+00B7,U+00D7,U+2013,U+2014,U+2018-201D,U+2026,U+2192"
uv run -q --with fonttools --with brotli python - "$1" "$U" <<'P'
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
src,u=sys.argv[1:]
def go(name,out,limits,uni):
    f=TTFont(f'{src}/{name}.ttf')
    o=subset.Options(); o.layout_features=['kern','liga','mark','calt']; o.hinting=False
    s=subset.Subsetter(o); s.populate(unicodes=subset.parse_unicodes(uni)); s.subset(f)
    f=instancer.instantiateVariableFont(f,limits); f.flavor='woff2'; f.save(out)
go('Archivo','docs/fonts/archivo.woff2',{'wght':(400,900),'wdth':(62,125)},u)
go('MartianMono','docs/fonts/mono.woff2',{'wght':(400,700),'wdth':100},'U+0020-007E')
P
