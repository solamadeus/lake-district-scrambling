from pathlib import Path
import json,subprocess,hashlib,math,csv,re,zipfile,posixpath
from urllib.parse import urlparse,unquote
import gpxpy,pymupdf as fitz
from pyproj import Transformer
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';OLD=P/'Share_Web';R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());checks=[];BASE='https://solamadeus.github.io/lake-district-scrambling/'
def check(n,c,detail=''):
 checks.append({'check':n,'pass':bool(c),'detail':detail})
 if not c:raise AssertionError(n+':'+str(detail))
def baseline(path):return subprocess.check_output(['git','-C',str(V),'show','64fa009:'+path])
check('389 records unchanged from review',json.loads(baseline('data/scrambles.json'))==SC);before=json.loads(baseline('data/circuits.json'));current={r['id']:r for r in R};check('Every circuit geometry unchanged in first publication',all(r['segments']==current[r['id']]['segments']and r['profiles']==current[r['id']]['profiles']for r in before));check('30 principal plans',sum(r['principal']for r in R)==30)
for p in (OLD/'gpx').glob('*'):
 if p.is_file():check('Original file preserved:'+p.name,(V/p.relative_to(OLD)).read_bytes()==p.read_bytes())
for p in (OLD/'downloads').rglob('*.pdf'):check('Original PDF preserved:'+p.name,hashlib.sha256((V/p.relative_to(OLD)).read_bytes()).digest()==hashlib.sha256(p.read_bytes()).digest())
for p in (V/'gpx').glob('*.gpx'):
 g=gpxpy.parse(p.read_text());check(p.name+' valid GPX',bool(g.tracks))
 if p.name.endswith('v2_DRAFT.gpx'):check(p.name+' single circuit track',len(g.tracks)==1 and all(s.extensions for s in g.tracks[0].segments))
for r in R:
 if not r['principal']:continue
 check(r['id']+' availability label',bool(r['availability_label'])and r['availability_label']not in ['A','B','C']);check(r['id']+' geometry summary and limits','basis'in r['geometry_summary']and r['geometry_summary']['gpx_limit']is not None)
 for key in ['gpx','pdf','review_pdf']:
  if r.get(key):check(r['id']+' '+key+' local target',(V/r[key]).is_file())
audit=json.loads((V/'research/geometry_audit_phase2.json').read_text());check('Independent90/17/6 connection audit',audit['original_circuit_connections']==90 and audit['over500m']==17 and audit['over1km']==6)
for path in list((V/'assets').glob('*-v2.js'))+[V/'assets/atlas.js']:
 res=subprocess.run(['node','--check',str(path)],capture_output=True,text=True);check(path.name+' syntax',res.returncode==0,res.stderr)
for url in re.findall(r'(?:src|href)="((?:assets|data)/[^\"]+)"',(V/'index.html').read_text()):check('HTML local asset:'+url,(V/url.split('?')[0]).exists())
newpdfs=list((V/'downloads/v2_circuits').glob('*.pdf'))+list((V/'downloads/regions').glob('*.pdf'))+[V/'downloads/Lake_District_V2_Review_Overview.pdf'];links=0;pages=0
for f in newpdfs:
 d=fitz.open(f);pages+=len(d)
 for p in d:
  words=p.get_text('words');check(f.name+' page'+str(p.number+1)+' bounds',all(w[0]>=0 and w[1]>=0 and w[2]<=p.rect.width+.5 and w[3]<=p.rect.height+.5 for w in words))
  for l in p.get_links():
   if l.get('uri'):
    u=l['uri'];links+=1;check('Published absolute PDF URI',urlparse(u).scheme in ['http','https','mailto'],u)
    if u.startswith(BASE):target=unquote(u[len(BASE):].split('#')[0].split('?')[0]);check('Published local PDF destination',not target or(V/target).is_file(),u)
   check('No relative launch links in published PDF',not l.get('file'),l.get('file'))
check('Public UI omits internal decision warning','Review proposal'not in (V/'assets/atlas.js').read_text());check('No eager34MB topography','topo_contours.json'not in(V/'assets/atlas.js').read_text())
(V/'research/phase1_validation.json').write_text(json.dumps({'checks':checks,'passed':sum(c['pass']for c in checks),'pages_checked':pages,'absolute_links_checked':links,'browser_checks':'Documented in publication report after CUA desktop/mobile/map/filter/weather checks.'},indent=2));print('PASS',len(checks),'checks;',pages,'PDF pages;',links,'absolute PDF links.')
