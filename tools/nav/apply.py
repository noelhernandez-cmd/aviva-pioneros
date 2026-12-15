#!/usr/bin/env python3
"""Navegación de Gestión Comercial: 14 pestañas -> 7 grupos con selector interno.
No toca ningún panel ni cálculo: solo reemplaza los botones del menú lateral y agrega una barra de vistas.
Uso: python3 tools/nav/apply.py [index.html]   (idempotente)"""
import sys,os,re
here=os.path.dirname(os.path.abspath(__file__))
idx=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'..','..','index.html')
s=open(idx,encoding='utf-8').read()
G=[("01 · General","general",[("general","Resumen"),("global","Meta Global"),("vertical","Metas por formato")]),
   ("02 · Calculadora","calculator",[("calculator","Calculadora")]),
   ("03 · Kioscos","kioscos",[("kioscos","Mes actual"),("performance","Desempeño"),("incubacion","Incubación"),("vacancies","Vacantes")]),
   ("04 · Mesa de Riesgos","risk",[("risk","Mesa de Riesgos"),("quality","Recuperación Calidad")]),
   ("05 · Reconocimientos","recognitions",[("recognitions","Reconocimientos")]),
   ("06 · Tarjetas Tácticas","tarjetas",[("tarjetas","Tarjetas Tácticas")]),
   ("07 · AVIVA BRAIN","history",[("history","AVIVA BRAIN"),("distribution","Distribución")])]
btns=''.join('<button type="button"%s data-mv-go="%s">%s</button>'%(' class="on"' if i==0 else '',g[1],g[0]) for i,g in enumerate(G))
css='''/*MVNAVCSS*/
.mv-subnav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px;padding:6px;background:#eef7f3;border:1px solid #cfe6dc;border-radius:14px;width:fit-content;max-width:100%}
.mv-subnav[hidden]{display:none!important}
.mv-subnav button{border:0;background:transparent;color:#0b5a46;font-weight:800;font-size:13px;padding:8px 14px;border-radius:10px;cursor:pointer}
.mv-subnav button:hover{background:#dff0e8}
.mv-subnav button.on{background:#0b7a5a;color:#fff}
.mv-subnav button[hidden]{display:none!important}
'''
sub='<div id="mvSubnav" class="mv-subnav" hidden>'+''.join('<button type="button" data-metric-view="%s" data-mv-in="%s" hidden>%s</button>'%(v,g[1],l) for g in G for v,l in g[2])+'</div>\n'
js='''/*MVNAV_START*/
(function(){
 var G=%s;
 var last={};
 function grpOf(v){for(var i=0;i<G.length;i++)for(var j=0;j<G[i][2].length;j++)if(G[i][2][j][0]===v)return G[i]}
 function sync(view){
  if(view==='coverage')view='general';if(view==='cosecha')view='tarjetas';
  var g=grpOf(view);if(!g)return;last[g[1]]=view;
  document.querySelectorAll('[data-mv-go]').forEach(function(b){b.classList.toggle('on',b.getAttribute('data-mv-go')===g[1])});
  var bar=document.getElementById('mvSubnav');if(!bar)return;
  bar.hidden=g[2].length<2;
  bar.querySelectorAll('[data-mv-in]').forEach(function(b){b.hidden=b.getAttribute('data-mv-in')!==g[1]});
 }
 var orig=window.setMetricView;
 window.setMetricView=function(view){var r=orig.apply(this,arguments);try{sync(view)}catch(e){console.error(e)}return r};
 document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-mv-go]');if(!b)return;var k=b.getAttribute('data-mv-go');window.setMetricView(last[k]||k)});
 sync('general');
})();
/*MVNAV_END*/
''' % (str([[g[0],g[1],[list(x) for x in g[2]]] for g in G]).replace("'",'"'))
js=js.replace('(’','(’')
# 1) botones del menú lateral
a=s.index('<div class="sidebar-metric-tabs" id="sidebarMetricTabs">')
b=s.index('</div>',a)
head='<div class="sidebar-metric-tabs" id="sidebarMetricTabs"><span>GESTIÓN COMERCIAL</span>'
s=s[:a]+head+btns+s[b:]
# 2) barra de vistas
if 'id="mvSubnav"' not in s:
    k=s.index('<div id="metricGeneralView"');s=s[:k]+sub+s[k:]
else:
    s=re.sub(r'<div id="mvSubnav".*?</div>\n',lambda m:sub,s,count=1,flags=re.S)
# 3) css
if '/*MVNAVCSS*/' in s: s=re.sub(r'/\*MVNAVCSS\*/.*?(?=</style>)',lambda m:css,s,count=1,flags=re.S)
else:
    k=s.rindex('</style>');s=s[:k]+css+s[k:]
# 4) js
blk='<script>'+js+'</script>'
if '/*MVNAV_START*/' in s: s=re.sub(r'<script>/\*MVNAV_START\*/.*?/\*MVNAV_END\*/\n</script>',lambda m:blk,s,flags=re.S)
else:
    k=s.rindex('</body>');s=s[:k]+blk+'\n'+s[k:]
open(idx,'w',encoding='utf-8').write(s);print('ok',len(s))
