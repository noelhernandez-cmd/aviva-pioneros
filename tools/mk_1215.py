import json,collections
old=json.load(open('patch_2026-12-14.json'))
d14,d15="2026-12-14","2026-12-15"
S14=collections.Counter(old['sales'][d14]);C14=collections.Counter(old['credits'][d14]);R14=collections.Counter(old['req'][d14])
# nuevas ventas del 14 (despues de las 17:21): (kiosco, hora MX, monto)
new14=[("0389",17,5000),("0456",17,2200),("0417",17,5000),("0452",17,5000),("0277",17,6000),("0278",18,5400),("0446",18,5000),("0265",18,12000),("0447",20,8000)]
H=collections.defaultdict(lambda:collections.defaultdict(int))
for k,h,a in new14: S14[k]+=a;C14[k]+=1;H[k][str(h)]+=a
# ventas del 15 (kiosco, hora MX, monto)
s15=[("0446",15,5000),("0276",14,6000),("0452",14,3700),("0446",13,5000),("0456",13,5000),("0407",13,8000),("0278",13,3000),("0268",12,8000),("0388",12,8000),("0276",12,2000),("0023",12,12000),("0274",11,10000),("0453",10,5000),("0452",13,2500),("0390",12,8000)]
S15=collections.Counter();C15=collections.Counter()
for k,h,a in s15: S15[k]+=a;C15[k]+=1;H[k][str(h)]+=a
r14new="0454 0390 0278 0442 0452 0446 0265 0452 0417 0447 0277 0023 0391 0441 0443 0278 0388 0407 0268 0452 0277 0417".split()
assert len(r14new)==22
R14.update(r14new)
r15="""0451 0455 0451 0023 0408 0453 0446 0456 0278 0278 0265 0407 0446 0416 0276 0453 0446 0444 0408 0407 0023 0452 0446 0415 0456 0412 0417 0456 0263 0442 0413 0407 0278 0453 0416 0418 0265 0456 0416 0412 0268 0446 0388 0416 0451 0276 0451 0023 0417 0278 0266 0275 0446 0391 0412 0274 0453 0453""".split()
assert len(r15)==58,len(r15)
R15=collections.Counter(r15)
print('14 dic: ventas',sum(S14.values()),'creditos',sum(C14.values()),'solicitudes',sum(R14.values()))
print('15 dic: ventas',sum(S15.values()),'creditos',sum(C15.values()),'solicitudes',sum(R15.values()))
patch={"cut":d15,"exp_at":"2026-12-15 15:56","replace_days":[d14,d15],
 "sales":{d14:dict(S14),d15:dict(S15)},"credits":{d14:dict(C14),d15:dict(C15)},"req":{d14:dict(R14),d15:dict(R15)},
 "hourly_add":{k:dict(v) for k,v in H.items()}}
json.dump(patch,open('patch_2026-12-15.json','w'),ensure_ascii=False)
