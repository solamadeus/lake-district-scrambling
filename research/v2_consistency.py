from pathlib import Path
import json,csv,copy,shutil
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2'
src={s['source_id']:s for s in csv.DictReader((V/'data/source_register.csv').open())}
R=json.loads((V/'research/new_circuit_proposals.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text())
for r in R:
 if r['id']=='21':r['source_ids']='V216;S01'
 if r['id']=='23' and len(r['logs'])==1:
  l=copy.deepcopy(r['logs'][0]);s=next(s for s in SC if s['scramble_id']=='SC388');l.update(number='2',pair='02',name=s['name'],grade=s['grade'],entry=None,start_grid='Lower entry unknown',entry_status='No reliable lower entry; Wetherlam summit is an onward landmark only',anchor_distance_m=None,online_description=src['V214']['url']);r['logs'].append(l)
 r['source_references']=[{'source_id':i,'title':src[i]['title'],'url':src[i]['url'],'limit':src[i]['use_and_limit']}for i in r['source_ids'].split(';') if i in src]
(V/'research/new_circuit_proposals.json').write_text(json.dumps(R,ensure_ascii=False,indent=2))
allr=json.loads((P/'Share_Web/data/circuits.json').read_text())+R
for s in SC:
 if s.get('audit_note'):s['audit_note']=s['audit_note'].replace('about644m','about650m')
 if s.get('dossier_url'):
  path=V/s['dossier_url'];d=json.loads(path.read_text());d['terrain_context']['source_id']='S37';d['terrain_context']['basis']='50m DEM samples within a100m neighbourhood of the source locator; coordinate precision is not a survey.'
  if d.get('audit_note'):d['audit_note']=d['audit_note'].replace('about644m','about650m')
  if s['name']=='The Bell':d['sources']=[{'source_id':i,'url':src[i]['url']} for i in ['V216','S01']]
  for x in d['sources']:
   if x['source_id']in src:x['url']=src[x['source_id']]['url']
  path.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
  s['dossier_summary']['terrain_context']=d['terrain_context']
(V/'data/priority_dossiers.json').write_text(json.dumps([json.loads(p.read_text())for p in sorted((V/'data/dossiers').glob('*.json'))],ensure_ascii=False,indent=2))
for path,data in [('data/circuits.json',allr),('data/scrambles.json',SC)]: (V/path).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':allr,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
# Correct exporter source references for future runs. Do not execute superseded builders.
p=Path('work/v2_enrich.py');t=p.read_text().replace("'V216;S49'","'V216;S01'").replace('about644m','about650m').replace("'S36 / OS Terrain50 DEM'","'S37'");p.write_text(t)
p=Path('work/v2_prepare_review.py');t=p.read_text().replace("source={s['source_id']:s for s in src}","source={s['source_id']:s for s in csv.DictReader((V/'data/source_register.csv').open())}").replace("source[i]['evidence_and_limit']","source[i]['use_and_limit']");p.write_text(t)
for name in ['v2_enrich.py','v2_prepare_review.py','v2_consistency.py']:shutil.copy2('work/'+name,V/'research'/name)
print('Normalised source references, combined dossiers and Wetherlam objective log.')
