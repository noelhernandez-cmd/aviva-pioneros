#!/usr/bin/env python3
"""Inserta o refresca el detalle de La Cosecha dentro del Tactical Weekly Report (13 · Tarjetas Tácticas).
Desde el 14/12/2026 ya no es una pestaña propia: vive en #ttWeekly y se muestra con el filtro por tarjeta.
Uso: python3 tools/cosecha/apply.py [index.html] [cosecha_snapshot.json]
Idempotente: si ya existen los marcadores, solo reemplaza el bloque del script y el snapshot."""
import sys,re,json,os
here=os.path.dirname(os.path.abspath(__file__))
idx=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'..','..','index.html')
snap=sys.argv[2] if len(sys.argv)>2 else os.path.join(here,'cosecha_snapshot.json')
s=open(idx,encoding='utf-8').read()
S=json.load(open(snap,encoding='utf-8'))
css=open(os.path.join(here,'view.css'),encoding='utf-8').read()
html=open(os.path.join(here,'view.html'),encoding='utf-8').read()
js=open(os.path.join(here,'view.js'),encoding='utf-8').read()
script='<script>/*COSECHA_START*/\nconst COSECHA_SNAP='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n'+js+'\n/*COSECHA_END*/</script>'
if '/*COSECHA_START*/' in s:
    s=re.sub(r'<script>/\*COSECHA_START\*/.*?/\*COSECHA_END\*/</script>',lambda m:script,s,flags=re.S)
else:
    anchor='<div id="ttWeeklyBody"></div>\n'
    assert s.count(anchor)==1,'no encuentro el Tactical Weekly Report'
    s=s.replace(anchor,anchor+' '+html.strip()+'\n',1)
    q='<div id="metricQualityView" class="metric-view"'
    assert s.count(q)==1
    s=s.replace(q,'<style>/*COSECHA_CSS*/'+css+'</style>\n'+q,1)
    k=s.rfind('</body>')
    s=s[:k]+script+'\n'+s[k:]
open(idx,'w',encoding='utf-8').write(s)
print('ok',len(s))
