#!/usr/bin/env python3
# Uso: merge_funnel.py mes.txt reciente.txt CORTE DESDE [index.html]
# Fila por tienda = [tasa aprobación, aprobados, desembolsados, venta, recientes sin desembolsar, monto reciente, pendientes del mes, monto pendiente]
import sys,re
mes,rec,cut,since=sys.argv[1:5]
path=sys.argv[5] if len(sys.argv)>5 else '/home/claude/aviva-pioneros/index.html'
PEND={'A','CD','DV','PD','ER'}
def parse(f):
    out=[]
    for l in open(f,encoding='utf-8'):
        p=l.strip().split('|')
        if len(p)==4: out.append((p[0],p[1],int(p[2]),float(p[3])))
    return out
S={}
for i,st,c,a in parse(mes):
    d=S.setdefault(i,{'tot':0,'R':0,'apr':0,'des':0,'venta':0.0,'pend':0,'pendAmt':0.0,'rec':0,'recAmt':0.0})
    if st=='RE': continue
    d['tot']+=c
    if st=='R': d['R']+=c; continue
    d['apr']+=c
    if st in ('D','P'): d['des']+=c; d['venta']+=a
    if st in PEND: d['pend']+=c; d['pendAmt']+=a
for i,st,c,a in parse(rec):
    if st in PEND:
        d=S.setdefault(i,{'tot':0,'R':0,'apr':0,'des':0,'venta':0.0,'pend':0,'pendAmt':0.0,'rec':0,'recAmt':0.0})
        d['rec']+=c; d['recAmt']+=a
s=open(path,encoding='utf-8').read()
a0=s.index('STORE_FUNNEL_202611={'); b0=s.index('};',a0)+2
old=s[a0:b0]
keys=re.findall(r"'([^']+\|\d{4})':",old)
parts=[]
for k in keys:
    i=k.split('|')[1]; d=S.get(i)
    if not d: print('SIN DATOS',k); continue
    tasa=round(d['apr']/d['tot'],2) if d['tot'] else 0
    parts.append("'%s': [%s, %d, %d, %.1f, %d, %d, %d, %d]"%(k,tasa,d['apr'],d['des'],d['venta'],d['rec'],round(d['recAmt']),d['pend'],round(d['pendAmt'])))
new="STORE_FUNNEL_202611={cut:'%s',since:'%s',rows:{%s}};"%(cut,since,', '.join(parts))
s=s[:a0]+new+s[b0:]
open(path,'w',encoding='utf-8').write(s)
op=[v for k,v in S.items() if k not in ('0496',)]
print('tiendas',len(keys),'sin catálogo',[k for k in S if not any(x.endswith('|'+k) for x in keys)])
print('pendientes del mes',sum(d['pend'] for d in S.values()),'$',round(sum(d['pendAmt'] for d in S.values())),'| últimas 72 h',sum(d['rec'] for d in S.values()),'$',round(sum(d['recAmt'] for d in S.values())))
