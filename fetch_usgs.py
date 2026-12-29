import json,time,urllib.request,urllib.parse
B='https://api.waterdata.usgs.gov/ogcapi/v0/collections/continuous/items?'
P=[('2024-06-01','2024-10-01'),('2024-10-01','2025-02-01'),('2025-02-01','2025-06-01'),('2025-06-01','2025-10-01'),('2025-10-01','2026-02-01'),('2026-02-01','2026-06-01'),('2026-06-01','2026-10-01'),('2026-10-01','2027-01-01')]
def get(par):
    out={}
    for a,b in P:
        u=B+urllib.parse.urlencode(dict(f='json',monitoring_location_id='USGS-415026070563603',parameter_code=par,time=f'{a}T00:00:00Z/{b}T00:00:00Z',limit=50000,properties='time,value',skipGeometry='true'))
        for k in range(6):
            try: j=json.load(urllib.request.urlopen(u,timeout=180));break
            except Exception as e: print(par,a,e);time.sleep(20*(k+1))
        else: raise SystemExit('failed')
        for f in j['features']:
            p=f['properties']
            if p['value'] is not None and p['time'][14:16]=='00': out[p['time'][:16]]=p['value']
        print(par,a,len(j['features']),flush=True);time.sleep(2)
    return out
A,W=get('00020'),get('00010')
with open('temperature.csv','w') as f:
    f.write('time_utc,air_c,water_c\n')
    for k in sorted({*A,*W}): f.write(f"{k},{A.get(k,'')},{W.get(k,'')}\n")
