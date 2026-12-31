from pathlib import Path
import json
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text())
r=next(r for r in R if r['id']=='23');l=r['logs'][1];upper=l.get('onward')or r['logs'][0]['onward'];l.update(name='Wetherlam Edge descent',entry=upper,onward=None,start_grid='Mapped Wetherlam summit approach landmark',entry_status='Upper approach landmark for the descent, not a confirmed beginning of technical moves',onward_anchor='Lower end of Wetherlam Edge descent / not established',onward_anchor_grid='unknown',onward_status='Lower boundary/continuation controls not reliably identified',anchor_distance_m=None)
# Existing source-backed current links supplement older inherited circuit links.
for r in R:
 if r.get('decision'):
  for l in r['logs']:
   if l['name']=='Jack’s Rake, Pavey Ark':l['online_description']='https://www.ukscrambles.com/lake-district-scrambles/jacks-rake/'
(V/'data/circuits.json').write_text(json.dumps(R,ensure_ascii=False,separators=(',',':')));(V/'research/new_circuit_proposals.json').write_text(json.dumps([r for r in R if r.get('decision')],ensure_ascii=False,separators=(',',':')))
for s in SC:
 if s.get('dossier_url'):
  path=V/s['dossier_url'];d=json.loads(path.read_text());d['associated_circuits']=s['circuits'];path.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
(V/'data/priority_dossiers.json').write_text(json.dumps([json.loads(p.read_text())for p in sorted((V/'data/dossiers').glob('*.json'))],ensure_ascii=False,indent=2));(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':R,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
p=V/'assets/atlas.js';t=p.read_text().replace("esc(r.supported_section_km??'unknown')","esc(r.supported_section_km==null||r.supported_section_km===''?'unknown':r.supported_section_km)").replace("esc(l.height_gain_m)","esc(l.height_gain_m==null||l.height_gain_m===''?'unknown':l.height_gain_m)").replace("' p'+esc(l.guidebook_page)","' · page '+esc(l.guidebook_page)").replace("esc(s.grid_resolution_m)","esc(s.grid_resolution_m??'unknown')").replace('Coordinate quarantined','Start marker withheld');p.write_text(t)
p=Path('work/v2_validate.py');t=p.read_text().replace("['logs'][1]['entry']is None","['logs'][1]['onward']is None");p.write_text(t)
p=Path('work/v2_field_sheets.py');t=p.read_text().replace("' | gain '","' | published gain '");p.write_text(t)
p=Path('work/v2_pdf/23_map.png');p.unlink(missing_ok=True)
print('Corrected descent-order landmark roles, unknown-value display and live source links.')
