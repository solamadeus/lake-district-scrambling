from pathlib import Path
import json,csv,hashlib,math,subprocess,re
from urllib.parse import urlparse,unquote
import gpxpy,pymupdf as fitz
from pyproj import Transformer
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';OLD=P/'Share_Web';R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());src={s['source_id']:s for s in csv.DictReader((V/'data/source_register.csv').open())};B=Transformer.from_crs(4326,27700,always_xy=True);checks=[]
def check(name,condition,detail=''):
 checks.append({'check':name,'pass':bool(condition),'detail':detail})
 if not condition:raise AssertionError(name+':'+str(detail))
check('389 unique stable scramble IDs',len(SC)==len({s['scramble_id']for s in SC})==389)
check('36 route entries /30 principal plans',len(R)==36 and sum(r['principal']for r in R)==30)
original=json.loads((OLD/'data/scrambles.json').read_text());byid={s['scramble_id']:s for s in SC};fields=['name','grade','height_gain_m','grid_reference','latitude','longitude','easting','northing','environmental_exclusion','is_rock_climb','quality_raw']
check('Original385 factual fields preserved',all(all(s.get(k)==byid[s['scramble_id']].get(k)for k in fields)for s in original))
oldroutes=json.loads((OLD/'data/circuits.json').read_text());routeids={r['id']:r for r in R};check('Original22 route objects preserved',all(r==routeids[r['id']]for r in oldroutes))
changed=[];preserved=0
for p in (OLD/'downloads').rglob('*.pdf'):
 q=V/p.relative_to(OLD)
 if not q.exists()or hashlib.sha256(p.read_bytes()).digest()!=hashlib.sha256(q.read_bytes()).digest():changed.append(str(p.relative_to(OLD)))
 else:preserved+=1
check('Every existing PDF byte-preserved',not changed,{'pdfs':preserved,'changed':changed})
for p in (OLD/'gpx').glob('*'):
 if p.is_file():check('Preserved original GPX/archive '+p.name,(V/p.relative_to(OLD)).read_bytes()==p.read_bytes())
new=[r for r in R if r.get('decision')];check('A/B/C decisions1/6/7',[sum(r['decision']==k for r in new)for k in 'ABC']==[1,6,7])
for r in R:
 for key in ['gpx','pdf','review_pdf']:
  if r.get(key):check(r['id']+' '+key+' link exists',(V/r[key]).is_file())
 if r.get('decision'):check(r['id']+' title begins Scramble',r['title'].startswith('Scramble'))
for r in new:
 check(r['id']+' all circuit source IDs resolved',all(i in src for i in r['source_ids'].split(';')))
 if r['decision']!='B':check(r['id']+' no forced GPX',not r['gpx']);continue
 g=gpxpy.parse((V/r['gpx']).read_text());check(r['id']+' one GPX track',len(g.tracks)==1);ss=g.tracks[0].segments;check(r['id']+' segment count matches manifest',len(ss)==len(r['segments']));supported=0
 for i,(seg,model)in enumerate(zip(ss,r['segments'])):
  check(r['id']+f' segment{i} role annotation',len(seg.extensions)==1 and seg.extensions[0].get('role')==model['attributes']['role'])
  check(r['id']+f' segment{i} coordinates faithful',len(seg.points)==len(model['points'])and all(math.hypot(*[a-b for a,b in zip(B.transform(p.longitude,p.latitude),B.transform(q[0],q[1]))])<.02 for p,q in zip(seg.points,model['points'])))
  if model['attributes']['role']=='supported':supported+=sum(math.dist(B.transform(*a[:2]),B.transform(*b[:2]))for a,b in zip(model['points'][:-1],model['points'][1:]))/1000
 check(r['id']+' supported distance excludes indicative',abs(supported-float(r['supported_section_km']))<.002)
 check(r['id']+' profiles only supported pieces',len(r['profiles'])==sum(s['attributes']['role']=='supported'for s in r['segments']))
 check(r['id']+' paired evidence waypoints',len(g.waypoints)==sum(bool(l.get(role))for l in r['logs']for role in ['entry','onward']))
check('No Wetherlam lower entry marker invented',byid['SC388']['coordinate_issue']and next(r for r in new if r['id']=='23')['logs'][1]['onward']is None)
check('Optional Catstycam not mandatory onward connection',next(r for r in new if r['id']=='16')['logs'][1]['onward']is None)
dossiers=[]
for s in SC:
 if not s.get('dossier_url'):continue
 d=json.loads((V/s['dossier_url']).read_text());dossiers.append(d);check(s['scramble_id']+' lazy dossier identity',d['scramble_id']==s['scramble_id']);check(s['scramble_id']+' source URLs resolve metadata',all(x['source_id']in src and x['url']==src[x['source_id']]['url']for x in d['sources']));check(s['scramble_id']+' DEM attribution and limit',d['terrain_context']['source_id']=='S37'and'Not cliff-face'in d['terrain_context']['limitation'])
check('125 dossiers /18 independent syntheses',len(dossiers)==125 and sum(d['description_status']=='short independent source synthesis'for d in dossiers)==18)
check('Combined dossier download matches lazy files',json.loads((V/'data/priority_dossiers.json').read_text())==sorted(dossiers,key=lambda d:d['scramble_id']))
manifest=json.loads((V/'assets/topo/manifest.json').read_text());check('61 detailed topographic tiles present',len(manifest['tiles'])==61 and all((V/x['path']).exists()for x in manifest['tiles'].values()));check('Eager34MB topography loading removed','topo_contours.json'not in (V/'assets/atlas.js').read_text()and'topo_context.json'not in (V/'assets/atlas.js').read_text())
for js in list((V/'assets').glob('*-v2.js'))+[V/'assets/atlas.js']:
 ret=subprocess.run(['node','--check',str(js)],capture_output=True,text=True);check(js.name+' syntax',ret.returncode==0,ret.stderr)
pdfrows=[];badlinks=[];newpdfs=list((V/'downloads/v2_circuits').glob('*.pdf'))+list((V/'downloads/regions').glob('*.pdf'))+[V/'downloads/Lake_District_V2_Review_Overview.pdf']
for f in newpdfs:
 d=fitz.open(f);check(f.name+' PDF readable',not d.is_encrypted and len(d)>0)
 for i,page in enumerate(d):
  words=page.get_text('words');outside=[w for w in words if w[0]<0 or w[1]<0 or w[2]>page.rect.width+.5 or w[3]>page.rect.height+.5];check(f.name+f' page{i+1} text in bounds',not outside)
  for link in page.get_links():
   uri=link.get('uri');file=link.get('file')
   if file and not (f.parent/unquote(file).split('#')[0]).resolve().exists():badlinks.append([str(f),file])
   if uri and not urlparse(uri).scheme:
    dest=unquote(uri).split('#')[0]
    if dest and not (f.parent/dest).resolve().exists():badlinks.append([str(f),uri])
  pdfrows.append({'pdf':str(f.relative_to(V)),'page':i+1,'words':len(words),'links':len(page.get_links()),'text_bounds':'pass'})
check('All relative PDF resource links resolve',not badlinks,badlinks)
check('14 new sheets are2 pages',all(len(fitz.open(V/r['review_pdf']))==2 for r in new))
check('Regional bundles cover30 plans once',sum(len(r['circuit_ids'])for r in json.loads((V/'data/regional_atlases.json').read_text()))==30)
check('Production main checkout clean',not subprocess.check_output(['git','-C',str(OLD),'status','--porcelain']).strip())
(V/'research/validation_checks.json').write_text(json.dumps(checks,indent=2));(V/'research/pdf_page_checks.csv').write_text('pdf,page,words,links,text_bounds\n'+'\n'.join(','.join(str(row[k])for k in ['pdf','page','words','links','text_bounds'])for row in pdfrows)+'\n');print('PASS',len(checks),'checks;',len(pdfrows),'PDF pages checked;',preserved,'original PDFs byte-preserved.')
