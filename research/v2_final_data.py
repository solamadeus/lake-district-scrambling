from pathlib import Path
import json,copy
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');R=json.loads((V/'research/new_circuit_proposals.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text())
r=next(x for x in R if x['id']=='16');l=r['logs'][1];l.update(onward=None,onward_anchor='Red Tarn col / exact onward coordinate not established; Catstycam is optional',onward_anchor_grid='unknown',onward_status='No confirmed col coordinate retained. Optional Catstycam is not the descent exit.',anchor_distance_m=None);r['discovery_lines']=r['discovery_lines'][:1]
for r in R:
 for l in r['logs']:
  if l['name']=='The Bell':l['online_description']='https://www.ukscrambles.com/lake-district-scrambles/the-bell/'
 for d in r['discovery_lines']:
  l=next((x for x in r['logs']if x.get('entry')and x.get('onward')and x['entry'][0]==d['coordinates'][0][1]),None)
  if l:d['indicative_displacement_m']=l['anchor_distance_m'];d['note']+='; displacement '+str(l['anchor_distance_m'])+'m, not scramble length'
for s in SC:
 if s.get('dossier_url'):
  d=json.loads((V/s['dossier_url']).read_text());s['dossier_summary']['exposure_context']=d['exposure_commitment']['value']
# Preserve original route objects exactly apart from additive optional field sheet links later.
old=json.loads((V/'data/circuits.json').read_text());allr=[r for r in old if not r.get('decision')]+R
for path,data in [('research/new_circuit_proposals.json',R),('data/circuits.json',allr),('data/scrambles.json',SC)]: (V/path).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':allr,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
print('Corrected Bell source, optional Catstycam semantics and filter provenance summaries.')
