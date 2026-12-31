from pathlib import Path
import json,math,collections
from shapely.geometry import shape,mapping,box
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');out=V/'assets/topo';out.mkdir(exist_ok=True);tiles=collections.defaultdict(list);overview=[];step=.08
for kind,file in [('contour','topo_contours.json'),('context','topo_context.json')]:
 data=json.loads((V/'assets'/file).read_text())
 for i,f in enumerate(data['features']):
  g=shape(f['geometry']);p=dict(f['properties']);p['_layer']=kind
  if g.is_empty:continue
  # Only lower-density cartography at overview; names remain searchable in source records.
  take=(kind=='contour' and float(p.get('PROP_VALUE',0))%100==0)or(kind=='context' and ((g.geom_type=='Point'and p.get('kind')in ['peak','village','hamlet'])or(p.get('kind')in ['water','wood','forest','river','road']and g.geom_type!='Point')))
  if take:
   sm=g.simplify(.00018,preserve_topology=True);overview.append({'type':'Feature','properties':p,'geometry':mapping(sm)})
  a,b,c,d=g.bounds
  for x in range(math.floor(a/step),math.floor(c/step)+1):
   for y in range(math.floor(b/step),math.floor(d/step)+1):
    clip=g.intersection(box(x*step,y*step,(x+1)*step,(y+1)*step))
    if clip.is_empty:continue
    tiles[(x,y)].append({'type':'Feature','properties':p,'geometry':mapping(clip)})
def save(path,features):path.write_text(json.dumps({'type':'FeatureCollection','features':features},separators=(',',':')))
save(out/'overview.json',overview);manifest={'step':step,'overview':'assets/topo/overview.json','tiles':{}}
for (x,y),fs in tiles.items():
 name=f'{x}_{y}.json';save(out/name,fs);manifest['tiles'][f'{x}_{y}']={'path':'assets/topo/'+name,'bytes':(out/name).stat().st_size}
(out/'manifest.json').write_text(json.dumps(manifest,separators=(',',':')))
summary={'original_topography_bytes':sum((V/'assets'/f).stat().st_size for f in ['topo_contours.json','topo_context.json']),'overview_bytes':(out/'overview.json').stat().st_size,'manifest_bytes':(out/'manifest.json').stat().st_size,'detail_tile_count':len(tiles),'max_detail_tile_bytes':max((out/v['path'].split('/')[-1]).stat().st_size for v in manifest['tiles'].values()),'detail_zoom_threshold':12,'low_data_option':'Overview only at all zoom levels; no detailed tiles'}
(V/'research/topography_performance.json').write_text(json.dumps(summary,indent=2));print(summary)
