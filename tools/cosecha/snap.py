import json,re
from an import *
s=open('/home/claude/aviva-pioneros/index.html',encoding='utf-8').read()
i=s.find('const INCENTIVE_HISTORY_2026=')+len('const INCENTIVE_HISTORY_2026=')
dec=json.JSONDecoder(); IH,_=dec.raw_decode(s[i:])
goals={ (g['fmt'],g['code']):g['full'] for g in json.load(open('/home/claude/data/metas_dic.json'))}
FM={"Sam’s":"Sam’s","SBA":"SBA","Walmart":"Walmart"}
CUT=dt.date(2026,12,13)   # último día completo
def inmonth(d,m): return d and d.strftime('%Y-%m')==m
def pct(a,b): return round(100*a/b,1) if b else None
P=[]
for k,(code,fmt,name,store) in CODE.items():
    R=[r for r in D if r['k']==k]
    key=f"{fmt}|{code}"
    novv=(IH.get(key,{}).get('nov') or {}).get('v')
    meta=goals.get((fmt,code))
    # ventas dic por closedate (hasta CUT)
    decv=sum(r['a'] for r in R if r['s']=='D' and inmonth(r['end'],'2026-12') and r['end']<=CUT)
    decn=len([r for r in R if r['s']=='D' and inmonth(r['end'],'2026-12') and r['end']<=CUT])
    novD=sum(r['a'] for r in R if r['s']=='D' and inmonth(r['end'],'2026-11'))
    def blk(m):
        Rm=[r for r in R if r['mes']==m]
        des=[r for r in Rm if r['s']=='D']; dif=[r for r in des if r['lag'] and r['lag']>0]
        return dict(n=len(Rm),a=sum(r['a'] for r in Rm),d=len(des),da=sum(r['a'] for r in des),
            same=len([r for r in des if r['lag']==0]),dif=len(dif),difa=sum(r['a'] for r in dif),
            can=len([r for r in Rm if r['s']=='C']),cana=sum(r['a'] for r in Rm if r['s']=='C'),
            pre=len([r for r in Rm if r['s']=='X']),prea=sum(r['a'] for r in Rm if r['s']=='X'),
            pen=len([r for r in Rm if r['s']=='P']),pena=sum(r['a'] for r in Rm if r['s']=='P'))
    def w7(m):
        Rm=[r for r in R if r['mes']==m and r['cd'].day<=7]
        ok=[r for r in Rm if r['s']=='D' and r['lag'] is not None and r['lag']<=7]
        return [len(ok),len(Rm)]
    stkP=[r for r in R if r['s']=='P']; stkX=[r for r in R if r['s']=='X']
    ag=lambda r:(NOW-r['cd']).days
    b=lambda f:[len([r for r in stkP if f(ag(r))]),sum(r['a'] for r in stkP if f(ag(r)))]
    # recuperados por closedate-mes (lag>0)
    rec_nov=[r for r in R if r['s']=='D' and r['lag'] and r['lag']>0 and inmonth(r['end'],'2026-11')]
    rec_dec=[r for r in R if r['s']=='D' and r['lag'] and r['lag']>0 and inmonth(r['end'],'2026-12')]
    P.append(dict(code=code,fmt=fmt,name=name,store=store,nov=blk('2026-11'),dic=blk('2026-12'),w7n=w7('2026-11'),w7d=w7('2026-12'),
      stk=dict(n=len(stkP),a=sum(r['a'] for r in stkP),xn=len(stkX),xa=sum(r['a'] for r in stkX),
        b7=b(lambda a:a<=7),b14=b(lambda a:8<=a<=14),b21=b(lambda a:15<=a<=21),b30=b(lambda a:a>=22)),
      recNov=[len(rec_nov),sum(r['a'] for r in rec_nov)],recDec=[len(rec_dec),sum(r['a'] for r in rec_dec)],
      lagAvg=(round(stt.mean([r['lag'] for r in rec_nov+rec_dec]),1) if rec_nov+rec_dec else None),
      novVenta=novv if novv is not None else novD, decVenta=decv, decN=decn, decMeta=meta))
# fix ordering as user list
order=['0444','0442','0389','0446','0443','0456','0418','0417','0454','0278','0413','0411','0266','0447','0263','0450','0448','0264']
P.sort(key=lambda p:order.index(p['code']))
# equipo: curva de recuperación (cohorte 1-13 nov, ya con 31 días)
mat=[r for r in D if r['mes']=='2026-11' and r['cd'].day<=13]
curve=[]
for k in (0,1,2,3,5,7,10,14,21,31):
    curve.append([k,pct(len([r for r in mat if r['s']=='D' and r['lag'] is not None and r['lag']<=k]),len(mat))])
canlag=[(r['end']-r['cd']).days for r in mat if r['s']=='C']
# semanas
weeks=[]
d0=dt.date(2026,11,2)
while d0<=CUT:
    d1=min(d0+dt.timedelta(days=6),CUT)
    cr=[r for r in D if d0<=r['cd']<=d1]
    rec=[r for r in D if r['s']=='D' and r['lag'] and r['lag']>0 and d0<=r['end']<=d1]
    can=[r for r in D if r['s']=='C' and r['end'] and d0<=r['end']<=d1]
    sn,sa=stock(D,d1)
    weeks.append(dict(l=f"{d0.day} {d0.strftime('%b')}–{d1.day} {d1.strftime('%b')}",apr=len(cr),aprA=sum(r['a'] for r in cr),same=len([r for r in cr if r['s']=='D' and r['lag']==0]),
      rec=len(rec),recA=sum(r['a'] for r in rec),can=len(can),canA=sum(r['a'] for r in can),stN=sn,stA=sa))
    d0+=dt.timedelta(days=7)
daily=[]; d=dt.date(2026,11,1)
while d<=CUT:
    n,a=stock(D,d); daily.append([d.strftime('%d/%m'),n,a]); d+=dt.timedelta(days=1)
S30=[r for r in D if r['cd']<=dt.date(2026,11,30) and not (r['s'] in('D','C') and r['end'] and r['end']<=dt.date(2026,11,30))]
def g(st): 
    x=[r for r in S30 if r['s']==st]; return [len(x),sum(r['a'] for r in x)]
nov30=dict(n=len(S30),a=sum(r['a'] for r in S30),rec=g('D'),can=g('C'),pen=g('P'),pre=g('X'))
S=json.loads(json.dumps(dict(nov30=nov30,cut='13 dic 2026',gen='14 dic 2026, 10:00',P=P,curve=curve,canMed=stt.median(canlag) if canlag else None,weeks=weeks,daily=daily),default=str))
json.dump(S,open('cosecha_snapshot.json','w'),ensure_ascii=False)
print(json.dumps(S['curve']),S['canMed'])
for w in weeks: print(w)
print(len(json.dumps(S,ensure_ascii=False)))
T=lambda f:sum(f(p) for p in P)
print('stock P',T(lambda p:p['stk']['n']),T(lambda p:p['stk']['a']),'X',T(lambda p:p['stk']['xn']),T(lambda p:p['stk']['xa']),'b30',T(lambda p:p['stk']['b30'][1]),T(lambda p:p['stk']['b30'][0]))
print('meta dic',T(lambda p:p['decMeta'] or 0),'venta dic',T(lambda p:p['decVenta']),'nov venta',T(lambda p:p['novVenta'] or 0))
print('w7 nov',T(lambda p:p['w7n'][0]),T(lambda p:p['w7n'][1]),'dic',T(lambda p:p['w7d'][0]),T(lambda p:p['w7d'][1]))
print('rec nov',T(lambda p:p['recNov'][0]),T(lambda p:p['recNov'][1]),'rec dic',T(lambda p:p['recDec'][0]),T(lambda p:p['recDec'][1]))
