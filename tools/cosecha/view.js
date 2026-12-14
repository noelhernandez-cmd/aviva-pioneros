var COSECHA_UI={esc:25,sort:'fmt'};
function cosechaSet(k,v){COSECHA_UI[k]=v;renderCosecha()}
function renderCosecha(){
var S=COSECHA_SNAP,P=S.P.slice(),el=document.getElementById('cosechaBody');if(!el)return;
var f$=function(n){return '$'+Math.round(n||0).toLocaleString('es-MX')};
var fk=function(n){n=n||0;return Math.abs(n)>=1e6?'$'+(n/1e6).toFixed(2)+' M':'$'+Math.round(n/1000).toLocaleString('es-MX')+' mil'};
var pc=function(a,b){return b?a/b*100:null};
var pf=function(x,d){return x==null?'—':x.toFixed(d||0)+'%'};
var T=function(l,fn){return l.reduce(function(a,p){return a+(fn(p)||0)},0)};
var esc=COSECHA_UI.esc/100;
var chip=function(v){if(v==null)return '<span class="cs-chip na">—</span>';return '<span class="cs-chip '+(v>=80?'ok':v>=70?'mid':'low')+'">'+v.toFixed(0)+'%</span>'};
/* ---------- totales ---------- */
var nv=T(P,function(p){return p.nov.n}),nd=T(P,function(p){return p.nov.d}),nva=T(P,function(p){return p.nov.a}),nda=T(P,function(p){return p.nov.da});
var gapN=Math.max(0,Math.ceil(nv*.8)-nd),gapA=nv?gapN*(nva/nv):0;
var rN=[T(P,function(p){return p.recNov[0]}),T(P,function(p){return p.recNov[1]})],rD=[T(P,function(p){return p.recDec[0]}),T(P,function(p){return p.recDec[1]})];
var canN=T(P,function(p){return p.nov.can}),canA=T(P,function(p){return p.nov.cana}),preN=T(P,function(p){return p.nov.pre}),preA=T(P,function(p){return p.nov.prea});
var sN=T(P,function(p){return p.stk.n}),sA=T(P,function(p){return p.stk.a}),xN=T(P,function(p){return p.stk.xn}),xA=T(P,function(p){return p.stk.xa});
var oN=T(P,function(p){return p.stk.b30[0]}),oA=T(P,function(p){return p.stk.b30[1]});
var meta=T(P,function(p){return p.decMeta}),vta=T(P,function(p){return p.decVenta});
var w7n=[T(P,function(p){return p.w7n[0]}),T(P,function(p){return p.w7n[1]})],w7d=[T(P,function(p){return p.w7d[0]}),T(P,function(p){return p.w7d[1]})];
var c7n=pc(w7n[0],w7n[1]),c7d=pc(w7d[0],w7d[1]);
var lagS=0,lagC=0;P.forEach(function(p){var c=p.recNov[0]+p.recDec[0];if(p.lagAvg!=null){lagS+=p.lagAvg*c;lagC+=c}});var lagAvg=lagC?lagS/lagC:null;
var n30=S.nov30,cv=S.curve,cvm={};cv.forEach(function(c){cvm[c[0]]=c[1]});
var impT=sA*esc;
/* ---------- KPIs ---------- */
var k=function(cls,b,t){return '<div class="cs-kpi '+cls+'"><b>'+b+'</b><span>'+t+'</span></div>'};
var kp='<div class="cs-kpis">'+
k(pc(nd,nv)>=80?'ok':pc(nd,nv)>=70?'mid':'bad',pf(pc(nd,nv),1),'Noviembre: aprobados que se desembolsaron ('+nd+' de '+nv+'). Objetivo 80%: faltaron '+gapN+' créditos, ≈ '+fk(gapA))+
k('',rN[0]+' · '+fk(rN[1]),'Recuperados en noviembre (aprobados un día y desembolsados después). Promedio '+(lagAvg==null?'—':lagAvg.toFixed(1))+' días')+
k(rD[0]?'mid':'bad',rD[0]+' · '+fk(rD[1]),'Recuperados en diciembre, al '+S.cut)+
k('bad',(canN+preN)+' · '+fk(canA+preA),'Aprobados de noviembre perdidos: '+canN+' cancelados y '+preN+' en pre-cancelación')+
k('mid',sN+' · '+fk(sA),'Por recuperar hoy (aprobados sin desembolsar). Más '+xN+' en pre-cancelación ('+fk(xA)+')')+
k('bad',oN+' · '+fk(oA),'Con 22 días o más: se cancelan a los 31 días, o sea antes de que cierre el mes')+
k('ok','+'+fk(impT)+' · +'+pf(pc(impT,meta),1),'Si recuperamos el '+COSECHA_UI.esc+'% del stock: ayuda a la meta de diciembre de estas 18 tiendas ('+fk(meta)+')')+'</div>';
/* ---------- lectura ---------- */
var rd='<div class="cs-read"><h4>Lectura rápida</h4><ul>'+
'<li><b>Noviembre cerró en '+pf(pc(nd,nv),1)+'</b> contra el 80% de objetivo. El '+pf(cvm[0],1)+' se desembolsa el mismo día y el '+pf(cvm[7],1)+' a los 7 días; de ahí a los 31 días solo suma '+pf(cvm[31]-cvm[7],1).replace('%',' pp')+'.</li>'+
'<li><b>La ventana de recuperación son los primeros 3 días.</b> Pasada esa ventana casi no se recupera: de los '+n30.n+' aprobados ('+fk(n30.a)+') que quedaron sin desembolsar al cierre de noviembre, en diciembre solo se recuperaron <b>'+n30.rec[0]+' ('+fk(n30.rec[1])+')</b> y se cancelaron <b>'+n30.can[0]+' ('+fk(n30.can[1])+')</b>.</li>'+
'<li><b>Diciembre todavía no muestra cambio en la conversión a 7 días:</b> '+pf(c7d,1)+' en las solicitudes del 1 al 7 dic contra '+pf(c7n,1)+' en las del 1 al 7 nov ('+w7d[0]+' de '+w7d[1]+' vs '+w7n[0]+' de '+w7n[1]+'). Muestra chica; ver pioneros abajo.</li>'+
'<li><b>Lo que hay en juego hoy:</b> '+fk(sA)+' por recuperar ('+pf(pc(sA,meta),1)+' de la meta de diciembre de estas tiendas), de los cuales '+fk(oA)+' vencen antes de fin de mes.</li>'+
'</ul></div>';
/* ---------- curva + semanas ---------- */
var lab={0:'Mismo día',1:'1 día',2:'2 días',3:'3 días',5:'5 días',7:'7 días',10:'10 días',14:'14 días',21:'21 días',31:'31 días'};
var cb=cv.map(function(c){return '<div class="cs-bar"><span>'+lab[c[0]]+'</span><i><u style="width:'+c[1]+'%"></u><s style="left:80%" title="Objetivo 80%"></s></i><b>'+c[1].toFixed(1)+'%</b></div>'}).join('');
var curva='<div class="cs-sec"><h4>¿Cuánto tiempo tardamos en recuperarlo?</h4><p class="sub">% acumulado de aprobados que ya se desembolsó, según los días desde la aprobación. Solicitudes aprobadas del 1 al 13 nov (ya con 31 días). La línea roja es el objetivo del 80%.</p>'+cb+'<p class="cs-note">Los recuperados tardan <b>'+(lagAvg==null?'—':lagAvg.toFixed(1))+' días</b> en promedio, pero la curva queda plana desde el día 3: lo que no se desembolsa en la primera semana casi nunca se recupera. Las cancelaciones llegan hasta el día '+(S.canMed||31)+'.</p></div>';
var wr=S.weeks.map(function(w,i){var last=i===S.weeks.length-1;return '<tr><td><b>'+w.l+'</b>'+(last?'<small>parcial, al '+S.cut+'</small>':'')+'</td><td class="n">'+w.apr+'</td><td class="n">'+w.same+'</td><td class="n"><b>'+w.rec+'</b><small>'+fk(w.recA)+'</small></td><td class="n '+(w.can?'cs-dn':'')+'">'+w.can+'<small>'+fk(w.canA)+'</small></td><td class="n"><b>'+w.stN+'</b><small>'+fk(w.stA)+'</small></td></tr>'}).join('');
var sem='<div class="cs-sec"><h4>Cómo se mueve, semana a semana</h4><p class="sub">Aprobados que entran, los que se recuperan después del primer día, los que se cancelan y el stock sin desembolsar al cierre de cada semana.</p><div class="cs-wrap"><table class="cs sm"><thead><tr><th>Semana</th><th class="n">Aprobados</th><th class="n">Mismo día</th><th class="n">Recuperados</th><th class="n">Cancelados</th><th class="n">Stock al cierre</th></tr></thead><tbody>'+wr+'</tbody></table></div></div>';
/* ---------- línea de stock ---------- */
var dly=S.daily,W=640,H=160,pl=44,pr=10,pt=26,pb=24,mx=Math.max.apply(null,dly.map(function(d){return d[2]})),x=function(i){return pl+i*(W-pl-pr)/(dly.length-1)},y=function(v){return pt+(1-v/mx)*(H-pt-pb)};
var pts=dly.map(function(d,i){return x(i).toFixed(1)+','+y(d[2]).toFixed(1)}).join(' '),iD=dly.findIndex(function(d){return d[0]==='01/12'}),iM=dly.reduce(function(m,d,i){return d[2]>dly[m][2]?i:m},0);
var svg='<svg class="cs-svg" viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Stock sin desembolsar por día">'+
[0,.5,1].map(function(f){var v=mx*f,yy=y(v);return '<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+yy+'" y2="'+yy+'" stroke="#e3eeea"/><text x="'+(pl-6)+'" y="'+(yy+3)+'" font-size="10" fill="#66756f" text-anchor="end">'+fk(v).replace(' mil','k')+'</text>'}).join('')+
'<line x1="'+x(iD)+'" x2="'+x(iD)+'" y1="'+pt+'" y2="'+(H-pb)+'" stroke="#b76e00" stroke-dasharray="3 3"/><text x="'+(x(iD)+4)+'" y="'+(H-pb-6)+'" font-size="10" fill="#b76e00">1 dic</text>'+
'<polyline points="'+pts+'" fill="none" stroke="#108f8e" stroke-width="2.4" stroke-linejoin="round"/>'+
'<circle cx="'+x(iM)+'" cy="'+y(dly[iM][2])+'" r="3.5" fill="#074739"/><text x="'+(x(iM)-6)+'" y="'+(y(dly[iM][2])-7)+'" font-size="10.5" fill="#074739" text-anchor="end" font-weight="700">máx. '+fk(dly[iM][2])+' ('+dly[iM][0]+')</text>'+
'<circle cx="'+x(dly.length-1)+'" cy="'+y(dly[dly.length-1][2])+'" r="3.5" fill="#16b877"/><text x="'+(W-pr)+'" y="'+(y(dly[dly.length-1][2])-8)+'" font-size="10.5" fill="#026149" text-anchor="end" font-weight="700">'+fk(dly[dly.length-1][2])+'</text>'+
[0,7,14,21,28,35,42].filter(function(i){return i<dly.length}).map(function(i){return '<text x="'+x(i)+'" y="'+(H-6)+'" font-size="10" fill="#66756f" text-anchor="middle">'+dly[i][0]+'</text>'}).join('')+'</svg>';
var linea='<div class="cs-sec"><h4>Stock por recuperar, día a día</h4><p class="sub">Aprobados sin desembolsar que siguen vivos (incluye pre-cancelación). Sube en noviembre; en diciembre baja por cancelaciones, no por recuperación.</p>'+svg+'</div>';
/* ---------- escenarios equipo ---------- */
var scn=[10,25,50,80].map(function(r){var a=sA*r/100;return '<tr><td><b>'+r+'%</b> del stock</td><td class="n">'+Math.round(sN*r/100)+'</td><td class="n">+'+f$(a)+'</td><td class="n">+'+pf(pc(a,meta),1)+'</td><td class="n">'+pf(pc(vta+a,meta),1)+'</td></tr>'}).join('')+'<tr><td><b>Solo lo que vence</b> (≥22 días)</td><td class="n">'+oN+'</td><td class="n">+'+f$(oA)+'</td><td class="n">+'+pf(pc(oA,meta),1)+'</td><td class="n">'+pf(pc(vta+oA,meta),1)+'</td></tr>';
var imp='<div class="cs-sec"><h4>¿Qué tanto nos ayudaría?</h4><p class="sub">Venta de diciembre al '+S.cut+': '+fk(vta)+' ('+pf(pc(vta,meta),1)+' de la meta de '+fk(meta)+' de las 18 tiendas). Qué pasa con la colocación si se recupera parte del stock actual ('+fk(sA)+').</p><div class="cs-wrap"><table class="cs sm"><thead><tr><th>Si recuperamos…</th><th class="n">Créditos</th><th class="n">Monto</th><th class="n">Puntos de meta</th><th class="n">Cumplimiento resultante</th></tr></thead><tbody>'+scn+'</tbody></table></div><p class="cs-note">Referencia: en noviembre se recuperaron '+rN[0]+' créditos ('+fk(rN[1])+'), el '+pf(pc(rN[1],T(P,function(p){return p.novVenta})),1)+' de la venta de noviembre de estas tiendas.</p></div>';
/* ---------- tabla por pionero ---------- */
var sorts={fmt:'Formato',stock:'Por recuperar $',old:'Vencen pronto $',imp:'Impacto'};
if(COSECHA_UI.sort==='stock')P.sort(function(a,b){return b.stk.a-a.stk.a});else if(COSECHA_UI.sort==='old')P.sort(function(a,b){return b.stk.b30[1]-a.stk.b30[1]});else if(COSECHA_UI.sort==='imp')P.sort(function(a,b){return pc(b.stk.a*esc,b.decMeta)-pc(a.stk.a*esc,a.decMeta)});
var prio=function(p){var o=p.stk.b30;if(o[0]>=5||o[1]>=40000)return '<span class="cs-chip low">Urgente</span>';if(p.stk.n>=3)return '<span class="cs-chip mid">Atender</span>';return '<span class="cs-chip ok">Al día</span>'};
var arrow=function(a,b){if(a==null||b==null)return '';var d=a-b;return '<small class="'+(d>=0?'cs-up':'cs-dn')+'">'+(d>=0?'▲ ':'▼ ')+Math.abs(d).toFixed(0)+' pp</small>'};
var row=function(p){var n=p.nov,d=p.dic,sv=p.stk,c7n_=pc(p.w7n[0],p.w7n[1]),c7d_=pc(p.w7d[0],p.w7d[1]),im=sv.a*esc,rc=p.recNov[0]+p.recDec[0];
return '<tr><td><b>'+p.name+'</b><small>'+p.store+' · '+p.code+'</small></td>'+
'<td class="n g">'+n.n+'</td><td class="n">'+chip(pc(n.d,n.n))+'<small>'+n.d+' desemb.</small></td><td class="n">'+n.dif+(n.dif?'<small>'+fk(n.difa)+'</small>':'')+'</td><td class="n '+((n.can+n.pre)?'cs-dn':'')+'">'+(n.can+n.pre)+'<small>'+fk(n.cana+n.prea)+'</small></td>'+
'<td class="n g">'+d.n+'</td><td class="n">'+chip(pc(d.d,d.n))+'<small>'+d.d+' desemb.</small></td><td class="n"><b>'+p.recDec[0]+'</b>'+(p.recDec[0]?'<small>'+fk(p.recDec[1])+'</small>':'')+'</td>'+
'<td class="n">'+(c7d_==null?'—':c7d_.toFixed(0)+'%')+'<small>'+p.w7d[0]+' de '+p.w7d[1]+'</small><small>nov '+(c7n_==null?'—':c7n_.toFixed(0)+'%')+' ('+p.w7n[0]+' de '+p.w7n[1]+') '+arrow(c7d_,c7n_)+'</small></td>'+
'<td class="n g"><b>'+sv.n+'</b><small>'+fk(sv.a)+'</small></td><td class="n '+(sv.b30[0]?'cs-dn':'')+'">'+sv.b30[0]+'<small>'+fk(sv.b30[1])+'</small></td><td class="n">'+sv.xn+'<small>'+fk(sv.xa)+'</small></td><td>'+prio(p)+'</td>'+
'<td class="n g">'+fk(p.decMeta)+'<small>venta '+fk(p.decVenta)+' · '+pf(pc(p.decVenta,p.decMeta))+'</small></td><td class="n"><b>+'+fk(im)+'</b><small>+'+pf(pc(im,p.decMeta),1)+' de meta</small></td></tr>'};
var tot=function(l,lbl){var a=T(l,function(p){return p.nov.n}),b=T(l,function(p){return p.nov.d}),dn=T(l,function(p){return p.dic.n}),dd=T(l,function(p){return p.dic.d}),m=T(l,function(p){return p.decMeta}),v=T(l,function(p){return p.decVenta}),sa=T(l,function(p){return p.stk.a}),
w7a=[T(l,function(p){return p.w7n[0]}),T(l,function(p){return p.w7n[1]})],w7b=[T(l,function(p){return p.w7d[0]}),T(l,function(p){return p.w7d[1]})],cc=pc(w7b[0],w7b[1]),cn=pc(w7a[0],w7a[1]);
return '<tr class="tot"><td>'+lbl+'</td><td class="n g">'+a+'</td><td class="n">'+chip(pc(b,a))+'<small>'+b+' desemb.</small></td><td class="n">'+T(l,function(p){return p.nov.dif})+'<small>'+fk(T(l,function(p){return p.nov.difa}))+'</small></td><td class="n">'+T(l,function(p){return p.nov.can+p.nov.pre})+'<small>'+fk(T(l,function(p){return p.nov.cana+p.nov.prea}))+'</small></td>'+
'<td class="n g">'+dn+'</td><td class="n">'+chip(pc(dd,dn))+'<small>'+dd+' desemb.</small></td><td class="n">'+T(l,function(p){return p.recDec[0]})+'<small>'+fk(T(l,function(p){return p.recDec[1]}))+'</small></td><td class="n">'+(cc==null?'—':cc.toFixed(0)+'%')+'<small>'+w7b[0]+' de '+w7b[1]+'</small><small>nov '+(cn==null?'—':cn.toFixed(0)+'%')+' ('+w7a[0]+' de '+w7a[1]+') '+arrow(cc,cn)+'</small></td>'+
'<td class="n g">'+T(l,function(p){return p.stk.n})+'<small>'+fk(sa)+'</small></td><td class="n">'+T(l,function(p){return p.stk.b30[0]})+'<small>'+fk(T(l,function(p){return p.stk.b30[1]}))+'</small></td><td class="n">'+T(l,function(p){return p.stk.xn})+'<small>'+fk(T(l,function(p){return p.stk.xa}))+'</small></td><td></td>'+
'<td class="n g">'+fk(m)+'<small>venta '+fk(v)+' · '+pf(pc(v,m))+'</small></td><td class="n">+'+fk(sa*esc)+'<small>+'+pf(pc(sa*esc,m),1)+' de meta</small></td></tr>'};
var body='';
if(COSECHA_UI.sort==='fmt'){['Sam’s','SBA','Walmart'].forEach(function(f){var l=P.filter(function(p){return p.fmt===f});body+='<tr class="sep"><td colspan="15">'+f+' · '+l.length+' pioneros</td></tr>'+l.map(row).join('')+tot(l,'Subtotal '+f)})}else{body=P.map(function(p){return row(p).replace('<small>'+p.store,'<small>'+p.fmt+' · '+p.store)}).join('')}
body+=tot(P,'Total 18 pioneros');
var btn=function(id,map,cur,fn){return Object.keys(map).map(function(v){return '<button type="button" class="'+(String(cur)===String(v)?'on':'')+'" onclick="'+fn+'(\''+id+'\','+(id==='esc'?v:'\''+v+'\'')+')">'+(id==='esc'?v+'%':map[v])+'</button>'}).join('')};
var ctl='<div class="cs-scn"><span>Impacto si recuperamos:</span>'+btn('esc',{10:1,25:1,50:1,80:1},COSECHA_UI.esc,'cosechaSet')+'<span style="margin-left:12px">Ordenar por:</span>'+btn('sort',sorts,COSECHA_UI.sort,'cosechaSet')+'</div>';
var tabla='<div class="cs-sec"><h4>Vista por pionero</h4><p class="sub">Una fila por pionero, con noviembre (cierre), diciembre (en curso) y lo que falta por recuperar hoy. <b>Aprobados</b> = solicitudes aprobadas del mes; <b>recuperados</b> = desembolsados después del día de aprobación; <b>por recuperar</b> = aprobados sin desembolsar; <b>≥22 días</b> = se cancelan a los 31.</p>'+ctl+'<div class="cs-wrap"><table class="cs"><thead><tr><th>Pionero · tienda</th><th class="n g">Nov aprobados</th><th class="n">Nov desembolsado</th><th class="n">Nov recuperados</th><th class="n">Nov perdidos</th><th class="n g">Dic aprobados</th><th class="n">Dic desembolsado</th><th class="n">Dic recuperados</th><th class="n">Conv. a 7 días (aprob. 1–7 dic)</th><th class="n g">Por recuperar hoy</th><th class="n">≥22 días</th><th class="n">Pre-cancel.</th><th>Prioridad</th><th class="n g">Meta dic · venta</th><th class="n">Impacto ('+COSECHA_UI.esc+'%)</th></tr></thead><tbody>'+body+'</tbody></table></div>'+
'<p class="cs-note">Fuente: HubSpot, pipeline de créditos, sin renovaciones; corte al '+S.cut+' (generado el '+S.gen+'). Aprobado = toda solicitud no rechazada; desembolsado = etapas Desembolso y Pagado. “Perdidos” = cancelados + pre-cancelación. La conversión de diciembre todavía madura: las solicitudes de los últimos días aún pueden desembolsarse, por eso la comparación justa es la conversión a 7 días. La tarjeta no tiene fecha de arranque registrada en el sistema; la comparación es noviembre contra diciembre.</p></div>';
el.innerHTML=kp+rd+'<div class="cs-two">'+curva+linea+'</div>'+sem+imp+tabla;
}
