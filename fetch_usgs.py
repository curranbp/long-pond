import json,time,urllib.request,urllib.parse,collections
B='https://api.waterdata.usgs.gov/ogcapi/v0/collections/continuous/items?'
def get(site,par):
    out={}
    for a,b in [('2024-06-01','2024-10-01'),('2024-10-01','2025-02-01'),('2025-02-01','2025-06-01'),('2025-06-01','2025-10-01'),('2025-10-01','2026-02-01'),('2026-02-01','2026-06-01'),('2026-06-01','2026-10-01'),('2026-10-01','2027-01-01')]:
        u=B+urllib.parse.urlencode(dict(f='json',monitoring_location_id='USGS-'+site,parameter_code=par,time=f'{a}T00:00:00Z/{b}T00:00:00Z',limit=50000,properties='time,value',skipGeometry='true'))
        for k in range(6):
            try: j=json.load(urllib.request.urlopen(u,timeout=180));break
            except Exception as e: print(site,par,a,e);time.sleep(20*(k+1))
        else: raise SystemExit('failed')
        for f in j['features']:
            p=f['properties']
            if p['value'] is not None: out[p['time'][:16]]=float(p['value'])
        print(site,par,a,len(j['features']),flush=True);time.sleep(2)
    return out
L=get('414945070560301','62615');A=get('415026070563603','62615');R=get('415026070563603','00045')
rain=collections.defaultdict(float);n=collections.Counter()
import datetime as D
for t,v in R.items():   # total for the hour ending on the hour
    d=D.datetime.fromisoformat(t);e=d if d.minute==0 else d.replace(minute=0)+D.timedelta(hours=1);k=e.strftime('%Y-%m-%dT%H:%M');rain[k]+=v;n[k]+=1
ks=sorted({t for t in [*L,*A] if t.endswith(':00')}|set(rain))
with open('hourly.csv','w') as f:
    f.write('time_utc,long_pond_ft,assawompset_ft,rain_in,rain_readings\n')
    for k in ks: f.write(f"{k},{L.get(k,'')},{A.get(k,'')},{round(rain[k],3) if k in n else ''},{n.get(k,0)}\n")
