"""Recuperación semanal de La Cosecha por kiosco.
Entrada: deals.tsv (kiosco, fecha creación, fecha cierre, etapa, monto; fechas locales CDMX), sin datos de clientes.
Salida: rec_weekly.json {weeks:[lunes ISO], cut, k:{code:[[ini,nuevos,rec,can,fin],...]}}."""
import json,sys,os,datetime as dt
here=os.path.dirname(os.path.abspath(__file__))
src=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'deals.tsv')
CUT=dt.date.fromisoformat(sys.argv[2]) if len(sys.argv)>2 else dt.date(2026,12,14)
DES={'1341580187','1341580189'};CAN='1341580192'
D=[]
for l in open(src,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<4: continue
    k,cr,cl,st=p[:4]; cd=dt.date.fromisoformat(cr); cld=dt.date.fromisoformat(cl) if cl else None
    s='D' if st in DES else 'C' if st==CAN else 'P'
    end=cld if s in('D','C') else None
    if s=='C' and end is None: end=cd
    D.append(dict(k=k,cd=cd,s=s,end=end,lag=(end-cd).days if s=='D' and end else None))
def stock(R,day): return len([r for r in R if r['cd']<=day and not (r['s'] in('D','C') and r['end'] and r['end']<=day)])
weeks=[];d0=dt.date(2026,11,2)
while d0<=CUT: weeks.append(d0); d0+=dt.timedelta(days=7)
out={}
for k in sorted({r['k'] for r in D}):
    R=[r for r in D if r['k']==k]; rows=[]
    for w in weeks:
        d1=min(w+dt.timedelta(days=6),CUT)
        ini=stock(R,w-dt.timedelta(days=1))
        cr=[r for r in R if w<=r['cd']<=d1]
        nuevos=len([r for r in cr if not (r['s']=='D' and r['lag']==0)])
        rec=len([r for r in R if r['s']=='D' and r['lag'] and d0_ok(r,w,d1)]) if False else len([r for r in R if r['s']=='D' and r['lag'] and r['lag']>0 and w<=r['end']<=d1])
        can=len([r for r in R if r['s']=='C' and w<=r['end']<=d1])
        rows.append([ini,nuevos,rec,can,stock(R,d1)])
    out[k]=rows
J=dict(weeks=[w.isoformat() for w in weeks],cut=CUT.isoformat(),k=out)
json.dump(J,open(os.path.join(here,'rec_weekly.json'),'w'),separators=(',',':'))
tot=[[sum(out[k][i][j] for k in out) for j in range(5)] for i in range(len(weeks))]
for w,t in zip(weeks,tot): print(w,t)
