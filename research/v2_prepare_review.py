from pathlib import Path
import json,csv,math,zipfile,copy,shutil
import numpy as np,gpxpy,gpxpy.gpx
from lxml import etree
from pyproj import Transformer
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';R=json.load((V/'research/new_circuit_proposals.json').open());SC=json.load((V/'data/scrambles.json').open());old=json.load((P/'Share_Web/data/circuits.json').open());B=Transformer.from_crs(4326,27700,always_xy=True);manifest=[];src=list(csv.DictReader((V/'research/source_register_v2.csv').open()));source={s['source_id']:s for s in csv.DictReader((V/'data/source_register.csv').open())}
for r in R:
 r['source_references']=[{'source_id':i,'title':source[i]['title'],'url':source[i]['url'],'limit':source[i]['use_and_limit']}for i in r['source_ids'].split(';')if i in source];r['profiles']=[]
 for s in r['segments']:
  if s['attributes']['role']!='supported':continue
  pp=s['points'];dist=[0]
  for a,b in zip(pp[:-1],pp[1:]):dist.append(dist[-1]+math.dist(B.transform(*a[:2]),B.transform(*b[:2]))/1000)
  r['profiles'].append({'name':s['attributes']['name'],'grade':s['attributes']['grade'],'_profile':[[round(d,4),p[2]]for d,p in zip(dist,pp)if p[2]is not None]})
 if not r['gpx']:continue
 g=gpxpy.gpx.GPX();g.name=r['title'];g.description=r['description']+'\n\n'+r['connection_review'];g.creator='Lake District Scrambling Atlas v2 review';g.nsmap['atlas']='https://solamadeus.github.io/lake-district-scrambling/schema/2';tr=gpxpy.gpx.GPXTrack(name=g.name,description=g.description);g.tracks.append(tr)
 for i,s in enumerate(r['segments'],1):
  ts=gpxpy.gpx.GPXTrackSegment();tr.segments.append(ts);tag=etree.Element('{https://solamadeus.github.io/lake-district-scrambling/schema/2}section')
  for k in ['role','name','grade','sources','confidence','note']:tag.set(k,str(s['attributes'].get(k,'')))
  ts.extensions.append(tag)
  for p in s['points']:ts.points.append(gpxpy.gpx.GPXTrackPoint(p[1],p[0],elevation=p[2]))
 for l in r['logs']:
  for role,coord in [('A',l['entry']),('B',l.get('onward'))]:
   if coord:g.waypoints.append(gpxpy.gpx.GPXWaypoint(coord[0],coord[1],name=l['pair']+role+' '+(l['name']+' ENTRY'if role=='A'else l['onward_anchor']+' ONWARD'),description=l['entry_status']if role=='A'else l['onward_status']))
 (V/r['gpx']).write_text(g.to_xml());q=gpxpy.parse((V/r['gpx']).read_text());assert len(q.tracks)==1 and len(q.tracks[0].segments)==len(r['segments']);lens=[]
 for s in r['segments']:lens.append((s['attributes']['role'],sum(math.dist(B.transform(*a[:2]),B.transform(*b[:2]))for a,b in zip(s['points'][:-1],s['points'][1:]))))
 manifest.append({'route_id':r['id'],'file':r['gpx'],'segments':len(r['segments']),'supported_km':r['supported_section_km'],'indicative_polyline_km':round(sum(d for role,d in lens if role!='supported')/1000,3),'longest_indicative_m':round(max([d for role,d in lens if role!='supported']or[0])),'validation':'XML and role separation pass; six map reviews inspected;17 long access requires further review','komoot_upload':'not authorised; not performed'})
with(V/'research/new_gpx_manifest.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=manifest[0]);w.writeheader();w.writerows(manifest)
with zipfile.ZipFile(V/'gpx/v2_new_draft_circuits.zip','w',zipfile.ZIP_DEFLATED)as z:
 for r in R:
  if r['gpx']:z.write(V/r['gpx'],Path(r['gpx']).name)
# Per-record lazy dossiers keep initial page data lighter than embedding125 detailed objects.
(V/'data/dossiers').mkdir(exist_ok=True)
for s in SC:
 if s.get('audit_note'):s['audit_note']=s['audit_note'].replace('about644m','about650m')
 d=s.pop('dossier',None)
 if d:
  d['terrain_context']['basis']='50m DEM samples within a100m neighbourhood of the source locator; coordinate precision is not a survey.'
  if d.get('audit_note'):d['audit_note']=d['audit_note'].replace('about644m','about650m')
  s['dossier_url']='data/dossiers/'+s['scramble_id']+'.json';s['dossier_summary']={'description_status':d['description_status'],'scramble_form':d['scramble_form'],'terrain_context':d['terrain_context'],'audit_note':d['audit_note']};(V/s['dossier_url']).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
allr=old+R;(V/'data/circuits.json').write_text(json.dumps(allr,ensure_ascii=False,separators=(',',':')));(V/'data/scrambles.json').write_text(json.dumps(SC,ensure_ascii=False,separators=(',',':')));(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':allr,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';');(V/'research/new_circuit_proposals.json').write_text(json.dumps(R,ensure_ascii=False,indent=2))
# Human-readable comparison/import notes; no personal Komoot import action.
rows=[];md='# New circuit proposals / review edition\n\nA = existing public activity example (scope limitations stated); B = independently assembled single draft GPX; C = map/description only. None is uploaded to your Komoot account. Draft does not mean verified technical geometry.\n\n| ID | Proposed title | Decision | File / reason |\n|---|---|---|---|\n';descs='# Proposed Komoot titles and descriptions — do not auto-upload\n\n'
for r in R:
 rows.append({'circuit_id':r['id'],'proposed_title':r['title'],'decision':r['decision'],'region':r['region'],'objectives':r['scramble_sections_and_grades'],'maximum_grade':r['max_grade'],'distance_km_planning_range':r['range_km'],'ascent_m_planning_range':r['range_ascent'],'duration_hours_planning_range':r['hours'],'supported_geometry_km':r['supported_section_km'],'gpx_file':r['gpx'],'existing_public_komoot':r['komoot_url'],'source_ids':r['source_ids'],'status':r['development_status'],'missing':r['missing']});md+=f'|{r["id"]}|{r["title"]}|{r["decision"]}|{r["gpx"] or r["independent_gpx_status"]}|\n';descs+='## '+r['title']+'\n\n'+r['description']+'\n\n'+r['connection_review']+'\n\nSources:\n'+'\n'.join(x['title']+': '+x['url']for x in r['source_references'])+'\n\n'
with(V/'research/circuit_proposal_inventory.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(V/'docs/CIRCUIT_PROPOSALS.md').write_text(md);(V/'docs/Proposed_Komoot_Titles_and_Descriptions.md').write_text(descs)
# Combined source register with the original metadata preserved.
orig=list(csv.DictReader((P/'Data/source_register.csv').open()))
for s in src:orig.append({'source_id':s['source_id'],'title':s['title'],'url':s['url'],'use_and_limit':s['evidence_and_limit'],'licence':s['reuse'],'checked_on':s['checked_on'],'access_method':'Public web/index; no restricted content or third-party GPX fetched.'})
with(V/'data/source_register.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=orig[0]);w.writeheader();w.writerows(orig)
raw=list(csv.DictReader((P/'Data/scramble_inventory.csv').open()));fields=list(raw[0])+['source_url','grade_variants_note','location_role','audit_note']
with(V/'data/scramble_inventory.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(SC)
for f in ['v2_audit.py','v2_build_routes.py','v2_enrich.py','v2_prepare_review.py','v2_geometry_review.py']:shutil.copy2('work/'+f,V/'research'/f)
print('Prepared',len(rows),'proposal entries,',len(manifest),'single draft GPXs and125 lazy dossiers.')
