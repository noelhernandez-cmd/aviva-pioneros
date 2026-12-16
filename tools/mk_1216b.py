import json,collections
old=json.load(open('patch_2026-12-15.json'))
d15,d16="2026-12-15","2026-12-16"
S={"0450":6000,"0263":8000,"0453":8000,"0408":5000,"0456":8000}
C={k:1 for k in S}
H={"0450":{"10":6000},"0263":{"11":8000},"0453":{"11":8000},"0408":{"11":5000},"0456":{"11":8000}}
req="0450 0456 0412 0263 0456 0023 0451 0453 0408 0267 0275 0416 0455 0274 0486 0278 0418 0453 0456 0442 0443 0450 0023 0456 0455 0274 0391".split()
assert len(req)==27
R=collections.Counter(req)
print('ventas',sum(S.values()),'creditos',sum(C.values()),'solicitudes',sum(R.values()))
p={"cut":d16,"exp_at":"2026-12-16 12:33","replace_days":[d16],"sales":{d16:S},"credits":{d16:C},"req":{d16:dict(R)},"hourly_add":H}
json.dump(p,open('patch_2026-12-16b.json','w'))
