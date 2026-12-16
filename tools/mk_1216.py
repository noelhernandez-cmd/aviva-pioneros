import json,collections
old=json.load(open('patch_2026-12-15.json'))
d15,d16="2026-12-15","2026-12-16"
S15=collections.Counter(old['sales'][d15]);C15=collections.Counter(old['credits'][d15]);R15=collections.Counter(old['req'][d15])
H=collections.defaultdict(lambda:collections.defaultdict(int))
new=[("0276",18,4000),("0023",18,3000),("0023",18,4000),("0268",17,5000),("0278",17,9000),("0441",17,5000),("0455",16,8000),("0451",16,5000),("0455",16,12000)]
for k,h,a in new: S15[k]+=a;C15[k]+=1;H[k][str(h)]+=a
r15new="0388 0278 0278 0268 0416 0455 0274 0455 0268 0274 0266 0456 0452 0389 0276 0023 0023 0268 0390 0455 0446 0455 0278 0275 0278 0456 0441 0452 0452 0447 0408 0455 0456 0412 0447".split()
assert len(r15new)==35,len(r15new)
R15.update(r15new)
r16="0023 0023 0279 0279 0277 0277 0278 0278 0388 0388 0450 0388".split()
assert len(r16)==12
R16=collections.Counter(r16)
print('15 dic: ventas',sum(S15.values()),'creditos',sum(C15.values()),'solicitudes',sum(R15.values()))
print('16 dic: solicitudes',sum(R16.values()))
patch={"cut":d16,"exp_at":"2026-12-16 09:56","replace_days":[d15,d16],
 "sales":{d15:dict(S15),d16:{}},"credits":{d15:dict(C15),d16:{}},"req":{d15:dict(R15),d16:dict(R16)},
 "hourly_add":{k:dict(v) for k,v in H.items()}}
json.dump(patch,open('patch_2026-12-16.json','w'),ensure_ascii=False)
