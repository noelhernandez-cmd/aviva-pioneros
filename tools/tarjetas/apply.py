#!/usr/bin/env python3
"""Vista de resultados «13 · Tarjetas Tácticas» (Tactical Weekly Report) en index.html.
Uso: python3 tools/tarjetas/apply.py [index.html]
Idempotente: si ya existen los marcadores TTR, solo reemplaza el script."""
import sys,os,re
here=os.path.dirname(os.path.abspath(__file__))
idx=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'..','..','index.html')
s=open(idx,encoding='utf-8').read()
js=open(os.path.join(here,'ttr.js'),encoding='utf-8').read()
css='/*TTRCSS*/'+open(os.path.join(here,'ttr.css'),encoding='utf-8').read()
import json,collections
F=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0]))
for i,name in enumerate(['tot','rej','dis']):
    fp=os.path.join(here,'funnel',name+'.tsv')
    if not os.path.exists(fp): continue
    for line in open(fp,encoding='utf-8'):
        k,w,n=line.split()
        F['2026-'+w[:2]+'-'+w[2:]][k][i]+=int(n)
FM=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0]))
for i,name in enumerate(['tot','rej','dis']):
    fp=os.path.join(here,'funnel','month_'+name+'.tsv')
    if not os.path.exists(fp): continue
    for line in open(fp,encoding='utf-8'):
        k,m,n=line.split()
        FM['2026-'+m][k][i]+=int(n)
fun='var TTR_FUNNEL_M='+json.dumps({w:dict(v) for w,v in sorted(FM.items())},separators=(',',':'))+';\n'
fun+='var TTR_FUNNEL='+json.dumps({w:dict(v) for w,v in sorted(F.items())},separators=(',',':'))+';\n'
R=collections.defaultdict(lambda:collections.defaultdict(int))
fp=os.path.join(here,'funnel','ref.tsv')
if os.path.exists(fp):
    for line in open(fp,encoding='utf-8'):
        k,w,n=line.split(); R['2026-'+w[:2]+'-'+w[2:]][k]+=int(n)
B=collections.defaultdict(dict)
fp=os.path.join(here,'funnel','bien.tsv')
if os.path.exists(fp):
    for line in open(fp,encoding='utf-8'):
        k,w,a1,a2,a3=line.split(); B['2026-'+w[:2]+'-'+w[2:]][k]=[int(a1),int(a2),int(a3)]
fun+='var TTR_BIEN='+json.dumps(dict(sorted(B.items())),separators=(',',':'))+';\n'
fun+='var TTR_REF='+json.dumps({w:dict(v) for w,v in sorted(R.items())},separators=(',',':'))+';\n'
fp=os.path.join(here,'..','cosecha','weekly','deals.json')
if os.path.exists(fp):
    fun+='var TTR_CSD='+open(fp,encoding='utf-8').read().strip()+';\n'
fp=os.path.join(here,'..','cosecha','weekly','recovered.json')
if os.path.exists(fp):
    fun+='var TTR_RECL='+open(fp,encoding='utf-8').read().strip()+';\n'
js=js.replace('/*TTR_START*/','/*TTR_START*/\n'+fun,1)
script='<script>'+js+'</script>'
if '/*TTR_START*/' in s:
    s=re.sub(r'<script>/\*TTR_START\*/.*?/\*TTR_END\*/\n?</script>',lambda m:script,s,flags=re.S)
    if '<style>/*TTRCSS*/' in s:
        s=re.sub(r'<style>/\*TTRCSS\*/.*?</style>',lambda m:'<style>'+css+'</style>',s,count=1,flags=re.S)
    else:
        i=s.index('<section class="ttw" id="ttWeekly">'); p=s.rfind('<style>',0,i)
        s=s[:p]+'<style>'+css+'</style>\n'+s[p:]
else:
    i=s.index('<div id="metricTarjetasView"')
    j=s.index('</section>',s.index('<section class="ttw" id="ttWeekly">'))+len('</section>')
    k=s.index('</div>',j)+len('</div>')
    blk=s[i:k]
    a=blk.index('<style>');b=blk.index('</style>',a)+8
    keep=blk[a:b]
    new=('<div id="metricTarjetasView" class="metric-view" style="display:none">\n'
     ' <div class="brain-head vac-head"><div class="brain-eyebrow">GESTIÓN COMERCIAL · RESULTADOS</div><h2>🃏 TARJETAS TÁCTICAS</h2><p>Tactical Weekly Report: qué está pasando con cada tarjeta, semana con semana, por formato y por kiosco.</p></div>\n'
     +keep+'\n<style>'+css+'</style>\n'
     '<section class="ttw" id="ttWeekly">\n'
     ' <div class="ttw-head"><div><small>COMMERCIAL OPERATING SYSTEM · LUNES 9:15</small><h3>Tactical Weekly Report</h3><p>Impacto en solicitudes, desembolsos y venta, con el detalle de cada tarjeta. Datos de HubSpot.</p></div>\n'
     ' <div class="ttw-ctrl"><label>Semana<select id="ttrWeek"></select></label><label>Tarjeta táctica<select id="ttrCard"></select></label><label>Formato<select id="ttrFmt"></select></label><label>Kiosco<select id="ttrKiosk"></select></label></div></div>\n'
     ' <div id="ttrBody"></div>\n'
     '</section>\n</div>')
    s=s[:i]+new+s[k:]
    old=re.search(r"if\(view==='tarjetas'\)\{try\{renderTarjetas\(\)\}.*?\}\}(?=\}\n)",s,re.S)
    assert old,'no encuentro la rama tarjetas de setMetricView'
    s=s[:old.start()]+"if(view==='tarjetas'){try{renderTTR()}catch(e){console.error(e)}}"+s[old.end():]
    p=s.rfind('</body>')
    s=s[:p]+script+'\n'+s[p:]
open(idx,'w',encoding='utf-8').write(s)
print('ok',len(s))
