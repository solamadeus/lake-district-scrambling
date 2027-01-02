"""Focused regression checks for the weather/discovery UI release; run from repository root."""
import csv,io,json,re,subprocess
from pathlib import Path
base='97dddd2'
def prior(p):return subprocess.check_output(['git','show',f'{base}:{p}'])
r=json.loads(Path('data/circuits.json').read_text());old=json.loads(prior('data/circuits.json'))
for a,b in zip(old,r):
 a=dict(a);b=dict(b)
 for k in ['evidence_review','source_references','missing','logs','mapped_path_issue','sources','source_ids','source_links']:
  a.pop(k,None);b.pop(k,None)
 if a['id']=='03':a.pop('weather_points',None);b.pop('weather_points',None)
 assert a==b,a['id']
assert len(old)==len(r)
for a,b in zip(old,r):assert set(a['source_ids'].split(';'))<=set(b['source_ids'].split(';'))
old_records=json.loads(prior('data/scrambles.json'));new_records=json.loads(Path('data/scrambles.json').read_text())
for a,b in zip(old_records,new_records):
 a=dict(a);b=dict(b);a.pop('dossier_summary',None);b.pop('dossier_summary',None);assert a==b,a['scramble_id']
assert len(old_records)==len(new_records)==389
changed=subprocess.check_output(['git','diff',base,'--name-only','--','gpx','downloads']).decode().splitlines()
assert set(changed)<= {'downloads/Route_Evidence_Update_2027-01-01.pdf'},changed
for a,b in zip(old,r):
 assert len(a['logs'])==len(b['logs'])
 for x,y in zip(a['logs'],b['logs']):
  if str(x.get('guidebook_page','')).isdigit():assert str(x['guidebook_page'])==str(y.get('guidebook_page')), (a['id'],x['name'],'lost established page')
  x=dict(x);y=dict(y)
  for k in ['guidebook','guidebook_page','online_description']:x.pop(k,None);y.pop(k,None)
  assert x==y,a['id']
old_sources=list(csv.DictReader(io.StringIO(prior('data/source_register.csv').decode())))
new_sources=list(csv.DictReader(Path('data/source_register.csv').open()))
assert old_sources==new_sources[:len(old_sources)]
assert len(new_sources)>=119 and len({r['source_id'] for r in new_sources})==len(new_sources)
html=Path('index.html').read_text();assets=re.findall(r'(?:src|href)="((?:assets|data)/[^"?]+\.(?:js|css))(?:\?[^\"]*)?"',html)
assert len(assets)==len(set(assets));assert all(Path(p).is_file() for p in assets)
assert html.index('weather-v2.js')<html.index('planning-v2.js')<html.index('mobile.js')
for p in Path('assets').glob('*.js'):subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
embedded=Path('data/atlas.js').read_text();data=json.loads(embedded[embedded.index('=')+1:].strip().rstrip(';'))
assert data['routes']==r;assert data['scrambles']==json.loads(Path('data/scrambles.json').read_text())
print('PASS protected circuit geometry/metrics/logs,389 catalogue records, original GPX/PDF bytes,115 existing source references,source uniqueness,data sync,asset paths/order and JS syntax')
