#!/usr/bin/env python3
"""Inserta o refresca la pestaña «15 · Incubación» en index.html (usa datos en vivo del tablero)."""
import sys,re,os
here=os.path.dirname(os.path.abspath(__file__))
idx=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'..','..','index.html')
s=open(idx,encoding='utf-8').read()
css=open(os.path.join(here,'view.css'),encoding='utf-8').read()
html=open(os.path.join(here,'view.html'),encoding='utf-8').read()
js=open(os.path.join(here,'view.js'),encoding='utf-8').read()
script='<script>/*INC_START*/\n'+js+'\n/*INC_END*/</script>'
# CSS de Kioscos replicado para esta pestaña
kio=''.join(re.sub(r'#metricKioscosView','#metricIncubacionView',m) for m in re.findall(r'<style[^>]*>.*?</style>',s,flags=re.S) if '#metricKioscosView' in m and '/*INC_CSS*/' not in m)
kio=re.sub(r'</?style[^>]*>','',kio)
style='<style>/*INC_CSS*/'+kio+css+'</style>'
if '/*INC_START*/' in s:
    s=re.sub(r'<script>/\*INC_START\*/.*?/\*INC_END\*/</script>',lambda m:script,s,flags=re.S)
    s=re.sub(r'<style>/\*INC_CSS\*/.*?</style>',lambda m:style,s,count=1,flags=re.S)
else:
    btn='<button type="button" data-metric-view="cosecha">14 · Cosecha</button>'
    assert btn in s
    s=s.replace(btn,btn+'<button type="button" data-metric-view="incubacion">15 · Incubación</button>',1)
    q='<div id="metricQualityView" class="metric-view"'
    assert s.count(q)==1
    s=s.replace(q,style+'\n'+html+'\n'+q,1)
    old="'tarjetas','cosecha'].forEach"
    assert s.count(old)==1
    s=s.replace(old,"'tarjetas','cosecha','incubacion'].forEach",1)
    old="if(view==='cosecha'){"
    assert s.count(old)==1
    s=s.replace(old,"if(view==='incubacion'){try{renderIncubacion()}catch(e){console.error(e)}}"+old,1)
    k=s.rfind('</body>'); s=s[:k]+script+'\n'+s[k:]
open(idx,'w',encoding='utf-8').write(s); print('ok',len(s))
