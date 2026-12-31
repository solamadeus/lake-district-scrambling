from pathlib import Path
import json,math,shutil,csv,re,hashlib,zipfile
import geopandas as gpd,rasterio
from pyproj import Transformer
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';R=json.loads((V/'data/circuits.json').read_text());SC=json.loads((V/'data/scrambles.json').read_text());ctx=gpd.read_file(P/'Data/open_data/topographic_context.gpkg');B=Transformer.from_crs(4326,27700,always_xy=True);T=Transformer.from_crs(27700,4326,always_xy=True);dem=rasterio.open(P/'Data/open_data/terrain50_lakes.tif')
for r in R:
 if not r['principal']:continue
 if r['segments']and r.get('weather_points'):
  pp=r['segments'][0]['points'][0];r['weather_points'][1]={'name':r['start']+' / approach','role':'circuit approach reference','latitude':round(pp[1],5),'longitude':round(pp[0],5),'locator_dem_m':round(pp[2])if len(pp)>2 and pp[2]is not None else None,'source':'Source-supported circuit GPX start; public approach point, not device position'}
 elif r.get('weather_points'):
  name={'16':'Glenridding','23':'Tilberthwaite','24':'Gatesgarth','25':'Gatesgarth','26':'Buttermere','27':'Wasdale Head','28':'Brotherikeld','29':'New Dungeon Ghyll'}.get(r['id']);q=ctx[(ctx.name==name)&ctx.geom_type.eq('Point')]
  if not q.empty:
   p=q.iloc[0].geometry;lo,la=T.transform(p.x,p.y);r['weather_points'][1]={'name':name,'role':'named valley / approach reference','latitude':round(la,5),'longitude':round(lo,5),'locator_dem_m':round(float(next(dem.sample([(p.x,p.y)]))[0])),'source':'Existing named map context; not an exact technical entry'}
 if not r['segments']:
  r['geometry_summary'].update(supported_km=None,indicative_km=None,longest_indicative_m=None,unresolved_sections=None,basis='No complete circuit track; totals and unresolved-section count not established. Published anchors only.')
(V/'data/circuits.json').write_text(json.dumps(R,ensure_ascii=False,separators=(',',':')));(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':R,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';')
# Keyboard access for source-location-only circuit plans.
p=V/'assets/discovery-v2.js';t=p.read_text();old="else for(const l of r.logs)if(l.entry)L.circleMarker(l.entry,{pane:'circuitContext',renderer:contextRenderer,radius:5,color:c,fillOpacity:.5,weight:2}).bindTooltip(esc(r.id+' / '+r.title)+' · map and notes').on('click',click).addTo(circuitOverview)";new="else for(const l of r.logs)if(l.entry){let dot=L.circleMarker(l.entry,{pane:'circuitContext',renderer:contextRenderer,radius:5,color:c,fillOpacity:.5,weight:2}).bindTooltip(esc(r.id+' / '+r.title)+' · map and notes').on('click',click).addTo(circuitOverview);const el=dot.getElement();if(first&&el){el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-label','View circuit '+r.id+' '+r.name);el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();click()}});first=false}}";assert old in t;t=t.replace(old,new);p.write_text(t)
# Expose uncertainty notes, not internal project states, on public route cards.
p=V/'assets/atlas.js';t=p.read_text().replace("+'<p class=\"muted\">'+esc(r.sharing_note)+'</p>'",'');t=t.replace('Six new single-circuit draft GPXs','Six additional planning GPXs').replace('↓ Draft circuit GPX','↓ Planning GPX');p.write_text(t)
# Keep a publication-era factual availability table separate from internal decision registers.
text='# Circuit availability and evidence\n\nPlanning GPXs contain source-supported pieces and explicit indicative sections. Map/notes plans have insufficient evidence for a complete circuit track. Public examples may differ from the intended itinerary; none of their geometry is copied.\n\n|ID|Mountain day|Availability|Main limitation|\n|---|---|---|---|\n'
for r in R:
 if r['principal']:text+='|'+r['id']+'|'+r['title']+'|'+r['availability_label']+'|'+r['missing'].replace('|','/')+'|\n'
(V/'docs/CIRCUIT_PROPOSALS.md').write_text(text)
# Update only the affected overview rendering instruction, not the underlying map datasets.
p=Path('work/p1_render_fields.py');s=p.read_text().replace("ax.plot([313500,318500],[495500,495500]","ax.plot([323500,328500],[495500,495500]").replace("ax.text(313500,496000,'5km'","ax.text(323500,496000,'5km'");p.write_text(s)
print('Finalised approach-specific weather, map-only metrics and understandable availability notes.')
