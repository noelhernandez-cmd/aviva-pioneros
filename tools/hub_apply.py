#!/usr/bin/env python3
"""Aplica un parche de datos de HubSpot al tablero (index.html).

Uso:  python3 tools/hub_apply.py parche.json [index.html]

Formato del parche (JSON):
{
  "cut": "2026-11-30",                 # último día hábil completo (corte oficial)
  "exp_at": "2026-12-01 00:20",        # fecha/hora de la extracción
  "replace_days": ["2026-11-30"],      # días que se reemplazan por completo (los demás se combinan)
  "sales":   {"2026-11-30": {"0023": 4700, ...}},   # monto desembolsado por kiosco y día
  "credits": {"2026-11-30": {"0023": 1, ...}},      # número de créditos por kiosco y día
  "req":     {"2026-11-30": {"0023": 4, ...}},      # solicitudes creadas por kiosco y día
  "hourly_add": {"0023": {"18": 4700, ...}}         # SOLO días nuevos: monto por hora (hora de México)
}
Reglas: venta = etapas Desembolso + Pagado por fecha de cierre (hora de México), sin renovaciones.
"""
import sys, re, json

def load_const(s, name):
    a = s.index('const %s=' % name) + len('const %s=' % name)
    obj, end = json.JSONDecoder().raw_decode(s[a:])
    return obj, a, a + end

def put_const(s, name, obj):
    _, a, b = load_const(s, name)
    return s[:a] + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + s[b:]

def sort_days(d):
    return {k: d[k] for k in sorted(d)}

def main():
    patch = json.load(open(sys.argv[1], encoding='utf-8'))
    path = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/aviva-pioneros/index.html'
    s = open(path, encoding='utf-8').read()
    consts = {n: load_const(s, n)[0] for n in ['HUBSPOT_DAILY_SALES', 'HUBSPOT_DAILY_CREDITS', 'HUBSPOT_DAILY_REQ', 'HUBSPOT_HOURLY_STORE_SALES']}
    replace = set(patch.get('replace_days', []))
    for key, name in [('sales', 'HUBSPOT_DAILY_SALES'), ('credits', 'HUBSPOT_DAILY_CREDITS'), ('req', 'HUBSPOT_DAILY_REQ')]:
        d = consts[name]
        for day, vals in patch.get(key, {}).items():
            if day in replace or day not in d:
                d[day] = dict(vals)
            else:
                d[day].update(vals)
        consts[name] = sort_days(d)
    h = consts['HUBSPOT_HOURLY_STORE_SALES']
    for sid, hrs in patch.get('hourly_add', {}).items():
        t = h.setdefault(sid, {})
        for hr, amt in hrs.items():
            t[str(hr)] = t.get(str(hr), 0) + amt
    for n, v in consts.items():
        s = put_const(s, n, v)
    if patch.get('exp_at'):
        s = re.sub(r'const HUBSPOT_EXPORT_AT="[^"]*"', 'const HUBSPOT_EXPORT_AT="%s"' % patch['exp_at'], s, 1)
        s = re.sub(r'const HUBSPOT_REQ_EXPORT_AT="[^"]*"', 'const HUBSPOT_REQ_EXPORT_AT="%s"' % patch['exp_at'], s, 1)
    # ---- recalcula los cortes acumulados del mes (MONTH_CUTS) ----
    cut = patch['cut']; mk = cut[:7]
    fmt = {}
    a = s.index('const STORE_MASTER=') + len('const STORE_MASTER=')
    master, _ = json.JSONDecoder().raw_decode(s[a:])
    for x in master: fmt[x[0]] = x[2]
    mx = re.search(r'var STORE_MASTER_EXTRA=', s)
    if mx:
        extra, _ = json.JSONDecoder().raw_decode(s[mx.end():])
        for x in extra: fmt[x[0]] = x[2]
    ma = s.index('const MONTH_CUTS={'); mb = s.index("'%s':[" % mk, ma)
    # lista de cortes existentes del mes
    lst_start = mb + len("'%s':" % mk)
    depth = 0; i = lst_start
    while True:
        c = s[i]
        if c == '[': depth += 1
        elif c == ']':
            depth -= 1
            if depth == 0: break
        i += 1
    old = s[lst_start:i + 1]
    old_dates = re.findall(r"date:'(\d{4}-\d\d-\d\d)'", old)
    old_sales = {}
    for m in re.finditer(r"\{date:'(\d{4}-\d\d-\d\d)',sales:\{(.*?)\},req:\{(.*?)\}\}", old, re.S):
        old_sales[m.group(1)] = {k: int(float(v)) for k, v in re.findall(r"'([^']+)':\s*(-?[\d.]+)", m.group(2))}
    dates = sorted(set(old_dates) | {cut})
    days = consts['HUBSPOT_DAILY_SALES']
    cuts = []; changed = []
    for d in dates:
        tot = {}
        for day in sorted(k for k in days if k.startswith(mk) and k <= d):
            for sid, amt in days[day].items():
                key = '%s|%s' % (fmt.get(sid, '?'), sid)
                tot[key] = tot.get(key, 0) + amt
        if d in old_sales and old_sales[d] != tot: changed.append(d)
        cuts.append((d, tot))
    new = '[' + ','.join("{date:'%s',sales:{%s},req:{}}" % (d, ', '.join("'%s': %d" % (k, v) for k, v in tot.items())) for d, tot in cuts) + ']'
    s = s[:lst_start] + new + s[i + 1:]
    open(path, 'w', encoding='utf-8').write(s)
    print('cortes recalculados que cambiaron:', changed, '| cortes totales', len(cuts))
    for day in sorted(set(patch.get('sales', {}))):
        print(day, 'créditos/venta/solicitudes', (sum(consts['HUBSPOT_DAILY_CREDITS'].get(day, {}).values()), sum(consts['HUBSPOT_DAILY_SALES'].get(day, {}).values()), sum(consts['HUBSPOT_DAILY_REQ'].get(day, {}).values())))

if __name__ == '__main__':
    main()
