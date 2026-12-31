from pathlib import Path
import json
from shapely.geometry import shape,mapping
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');p=V/'assets/topo/overview.json';d=json.loads(p.read_text());out=[]
for f in d['features']:
 g=shape(f['geometry']);k=f['properties'].get('kind')
 if k=='road'and g.length<.008:continue
 if k in ['wood','forest','water']and g.area<.000015:continue
 f['geometry']=mapping(g.simplify(.0003,preserve_topology=True));f['properties']['_bounds']=list(g.bounds);out.append(f)
p.write_text(json.dumps({'type':'FeatureCollection','features':out},separators=(',',':')))
p=V/'research/topography_performance.json';d=json.loads(p.read_text());d.update(overview_bytes=(V/'assets/topo/overview.json').stat().st_size,overview_features=len(out),initial_reduction_percent=round(100*(1-(V/'assets/topo/overview.json').stat().st_size/d['original_topography_bytes']),1));p.write_text(json.dumps(d,indent=2));print(d)
