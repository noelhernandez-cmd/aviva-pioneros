import json,collections,datetime as dt
raw="""0407|23:20|8000
0456|22:40|4000
0023|22:50|2900
0456|23:00|3000
0446|22:10|5000
0279|22:10|5000
0412|22:10|3000
0023|22:10|5600
0451|21:40|5000
0408|20:20|5000
0263|20:00|8000
0444|20:00|6000
0263|19:40|3000
0451|19:30|5000
0412|19:30|6000
0455|19:30|5000
0444|19:00|8000
0268|18:50|8000
0455|18:30|5000
0456|18:40|5000
0444|18:10|6000
0412|18:00|8000
0453|18:00|8000
0417|17:40|4000
0263|17:40|5000
0277|17:50|8000""".split("\n")
assert len(raw)==26
S=collections.defaultdict(int);C=collections.defaultdict(int);H=collections.defaultdict(lambda:collections.defaultdict(int))
for l in raw:
    k,t,a=l.split("|");a=int(a);h=int(t[:2])-6
    S[k]+=a;C[k]+=1;H[k][str(h)]+=a
req="""0415 0455 0453 0415 0456 0407 0023 0389 0455 0446 0441 0444 0023 0456 0415 0023 0408 0456 0446 0415 0279 0412 0454 0023 0415 0455 0451 0407 0415 0407 0264 0407 0277 0408 0453 0275 0263 0278 0365 0444 0412 0453 0263 0451 0412 0455 0451 0444 0268 0417 0388 0455 0456 0453 0444 0446 0412 0453 0417 0263 0264 0277 0412 0417 0408 0451 0450 0450""".split()
assert len(req)==68, len(req)
R=collections.Counter(req)
print('ventas',sum(S.values()),'creditos',sum(C.values()),'solicitudes',sum(R.values()))
d="2026-12-14"
patch={"cut":d,"exp_at":"2026-12-14 17:21","replace_days":[d],"sales":{d:dict(S)},"credits":{d:dict(C)},"req":{d:dict(R)},"hourly_add":{k:dict(v) for k,v in H.items()}}
json.dump(patch,open("patch_2026-12-14.json","w"),ensure_ascii=False)
