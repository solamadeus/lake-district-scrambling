from pathlib import Path
import json,csv
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());new=[r for r in R if r.get('decision')]
for r in new:
 if r['decision']=='B'and r['id']!='17':r['development_status']='draft:map reviewed; technical lines and some boundaries remain approximate'
for s in SC:
 s['circuits']=sorted(set(s['circuits']+[r['id']for r in new if any(l['name']==s['name']or(s['name']=='Swirral Edge'and l['name']=='Swirral Edge descent')for l in r['logs'])]))
for path,data in [('data/circuits.json',R),('research/new_circuit_proposals.json',new),('data/scrambles.json',SC)]: (V/path).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':R,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
queue=list(csv.DictReader((V/'research/priority_record_research_queue.csv').open()))
for row in queue:
 d=json.loads((V/'data/dossiers'/f'{row["scramble_id"]}.json').read_text());row['sources']=';'.join(s['source_id']for s in d['sources'])
with(V/'research/priority_record_research_queue.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=queue[0]);w.writeheader();w.writerows(queue)
crags=json.loads((V/'data/climbing_venues.json').read_text());byid={s['scramble_id']:s for s in SC}
for c in crags:
 for s in c['nearby_scrambles']:s['record_type']=byid[s['scramble_id']]['type']
(V/'data/climbing_venues.json').write_text(json.dumps(crags,ensure_ascii=False,indent=2))
p=V/'assets/climbing-v2.js';t=p.read_text().replace('Nearby scramble discovery','Nearby objective discovery').replace("+s.distance_m+'m</p>'","+s.distance_m+'m · '+esc(s.record_type)+'</p>'");p.write_text(t)
p=V/'assets/discovery-v2.js';t=p.read_text().replace("if(r?.source_references?.length)","if(r?.review_pdf){let a=document.createElement('a');a.className='action';a.href=r.review_pdf;a.textContent='↓ Review field sheet';$('detail').querySelector('.actions').append(a)}if(r?.source_references?.length)");p.write_text(t)
p=V/'assets/topography-v2.js';t=p.read_text().replace('points=0;','points=0,labels=[];').replace("||points++>(z>=13?70:24))continue;L.circleMarker", "||points++>(z>=13?70:24))continue;const xy=map.latLngToContainerPoint([g.coordinates[1],g.coordinates[0]]);let labelOK=!labels.some(q=>Math.abs(q.x-xy.x)<80&&Math.abs(q.y-xy.y)<18);if(labelOK)labels.push(xy);L.circleMarker").replace('permanent:z>=12','permanent:z>=12&&labelOK');p.write_text(t)
