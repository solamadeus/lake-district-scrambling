from pathlib import Path
import json
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());names={s['name']:s for s in SC}
for r in R:
 if not r.get('decision'):continue
 for l in r['logs']:
  s=names.get(l['name'])or(names.get('Swirral Edge')if l['name']=='Swirral Edge descent'else None)
  if not s:continue
  if not l['height_gain_m']and s['height_gain_m']is not None:l['height_gain_m']=s['height_gain_m'];l['height_gain_basis']='Published catalogue approximate gain; not DEM/chord length';l['height_gain_source_id']=s['source_id']
  if l['quality']in ['not established','unknown','not independently rated']and s['quality_stars']is not None:l['quality']=s['quality_display'];l['quality_source_id']=s['source_id']
for path,data in [('data/circuits.json',R),('research/new_circuit_proposals.json',[r for r in R if r.get('decision')])]: (V/path).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':R,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
print('Filled supported published gain/quality facts in new logs; no new technical geometry.')
