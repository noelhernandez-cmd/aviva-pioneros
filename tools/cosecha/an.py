import json,datetime as dt,collections,statistics as stt
D=json.load(open('deals_raw.json'))
def md(t): return (dt.datetime.fromisoformat(t.replace('Z','+00:00'))-dt.timedelta(hours=6)).date() if t else None
DES={'1341580187','1341580189'}; CAN='1341580192'; PRE='1341580191'
NOW=dt.date(2026,12,14)
for d in D:
    d['cd']=md(d['cr']); d['cld']=md(d['cl']); d['lmd']=md(d['lm'])
    if d['st'] in DES: d['s']='D'; d['end']=d['cld']
    elif d['st']==CAN: d['s']='C'; d['end']=d['cld'] or d['lmd']
    elif d['st']==PRE: d['s']='X'; d['end']=None
    else: d['s']='P'; d['end']=None
    d['mes']=d['cd'].strftime('%Y-%m')
    d['lag']=(d['end']-d['cd']).days if d['s']=='D' and d['end'] else None
CODE={'#0444 - NIC SAM':('0444',"Sam’s",'Juan Carlos Alcántara','Nicolás Romero'),'#0442 - TEC SAM':('0442',"Sam’s",'Luis Fernando Soto','Tecámac'),'#0389 - CAP SAM':('0389',"Sam’s",'Hugo Ramírez','Vía Capú'),'#0446 - TUL SAM':('0446',"Sam’s",'Miguel Vaquero','Tulancingo'),'#0443 - SAN SAM':('0443',"Sam’s",'Salvador Curiel','Santín'),
'#0456 - TEO SBA':('0456','SBA','Amairani Guzmán','Teotihuacán'),'#0418 - COA SBA':('0418','SBA','Eduardo Mendoza','Coatepec Sur'),'#0417 - COM SBA':('0417','SBA','Eliseo Velázquez','Comitán'),'#0454 - TLA SBA':('0454','SBA','Fernando Hernández','Tlalnepantla'),'#0278 TLX BA':('0278','SBA','Jorge Vázquez','Tlaxcala'),'#0413 - PCH SBA':('0413','SBA','Pamela Viruet','Plaza Chimalhuacán'),
'#0411 - COA WM':('0411','Walmart','Ana Rivera','Coatzacoalcos'),'#0266 - DOM WM':('0266','Walmart','Axel Quiñónez','Domingo Díez'),'#0447 - NIC WM':('0447','Walmart','Belén Fuentes','Nicolás Romero'),'#0263 - LRZ WM':('0263','Walmart','Marcos Vinicio','Los Reyes Zumpango'),'#0450 - CRU WM':('0450','Walmart','Marisol Ruiz','La Cruz'),'#0448 - SAN WM':('0448','Walmart','Tulio Villaseñor','San José Tecámac'),'#0264 - PLA WM':('0264','Walmart','Vianet Agama','Plaza El Paseo')}
def stock(rows,day):
    s=[r for r in rows if r['cd']<=day and not (r['s'] in('D','C') and r['end'] and r['end']<=day)]
    return len(s),sum(r['a'] for r in s)
def summ(rows,label):
    out={}
    for mes in ('2026-11','2026-12'):
        R=[r for r in rows if r['mes']==mes]
        des=[r for r in R if r['s']=='D']; same=[r for r in des if r['lag']==0]; dif=[r for r in des if r['lag'] and r['lag']>0]
        out[mes]=dict(apr=len(R),aprA=sum(r['a'] for r in R),des=len(des),desA=sum(r['a'] for r in des),same=len(same),dif=len(dif),difA=sum(r['a'] for r in dif),
          can=len([r for r in R if r['s']=='C']),canA=sum(r['a'] for r in R if r['s']=='C'),pre=len([r for r in R if r['s']=='X']),preA=sum(r['a'] for r in R if r['s']=='X'),
          pen=len([r for r in R if r['s']=='P']),penA=sum(r['a'] for r in R if r['s']=='P'),
          medlag=(stt.median([r['lag'] for r in dif]) if dif else None),avglag=(round(stt.mean([r['lag'] for r in dif]),1) if dif else None))
    return out
if __name__=='__main__':
    print('TEAM'); s=summ(D,'team')
    for m,v in s.items(): print(m,v)
    for day in [dt.date(2026,11,15),dt.date(2026,11,23),dt.date(2026,11,30),dt.date(2026,12,7),dt.date(2026,12,13)]: print(day,stock(D,day))
    # Nov cohort evolution: stock at Nov30 outcomes
    S30=[r for r in D if r['cd']<=dt.date(2026,11,30) and not (r['s'] in('D','C') and r['end'] and r['end']<=dt.date(2026,11,30))]
    c=collections.Counter(r['s'] for r in S30); print('stock30 outcomes',c, sum(r['a'] for r in S30))
    rec=[r for r in S30 if r['s']=='D']; print('recuperados dic de stock30',len(rec),sum(r['a'] for r in rec),'lag med',stt.median([r['lag'] for r in rec]),'dias desde 30nov med',stt.median([(r['end']-dt.date(2026,11,30)).days for r in rec]))
    # recovered per day in Dec of stock30
    byday=collections.Counter(); amt=collections.Counter()
    for r in rec: byday[r['end']]+=1; amt[r['end']]+=r['a']
    print(sorted((str(k),v,amt[k]) for k,v in byday.items()))
