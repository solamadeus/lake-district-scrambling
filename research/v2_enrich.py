from pathlib import Path
import json,csv,math,re,copy,collections
import numpy as np,rasterio,geopandas as gpd
from shapely.geometry import Point
from pyproj import Transformer
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';D=P/'Data';R=json.load((V/'research/new_circuit_proposals.json').open());base=json.load((V/'data/scrambles.json').open());base=[s for s in base if int(s['scramble_id'][2:])<=385];old=json.load((P/'Share_Web/data/circuits.json').open());logs=list(csv.DictReader((D/'circuit_scrambling_log.csv').open()));source=list(csv.DictReader((V/'research/source_register_v2.csv').open()));src={s['source_id']:s for s in source};osm=json.load((D/'open_data/osm_paths.json').open());nodes={int(k):v for k,v in osm['nodes'].items()};T=Transformer.from_crs(27700,4326,always_xy=True);B=Transformer.from_crs(4326,27700,always_xy=True);dem=rasterio.open(D/'open_data/terrain50_lakes.tif');Z=dem.read(1);ctx=gpd.read_file(D/'open_data/topographic_context.gpkg');names=list(csv.DictReader((D/'open_data/os_open_names_lakes.csv').open()))
def point(name):
 q=ctx[(ctx.name==name)&ctx.geom_type.eq('Point')]
 if not q.empty:g=q.iloc[0].geometry;return list(T.transform(g.x,g.y))
 q=next((x for x in osm['pois']if x['tags'].get('name')==name),None)
 if q:return[q['lon'],q['lat']]
 n=next((n for n in names if n['NAME1']==name),None)
 if n:return list(T.transform(float(n['GEOMETRY_X']),float(n['GEOMETRY_Y'])))
 return None

def evalZ(p):
 x,y=B.transform(*p);row,col=dem.index(x,y)
 return float(Z[row,col])if 0<=row<Z.shape[0]and 0<=col<Z.shape[1]and Z[row,col]>=0 else -1
# Four new records:published locations retain their exact provenance and role.
fw=next(w for w in osm['ways']if w['id']==112012421);ends=[nodes[int(fw['nodes'][0])],nodes[int(fw['nodes'][-1])]];fl=min(ends,key=evalZ)
adds=[('SC386','Swirral Edge','1','Northern and eastern fells','NY342153',list(T.transform(334200,515300)),'V202;V203','Published upper-ridge locator, useful for descent; not a confirmed lower ascent entry.','Conventional summerG1; Walking in the Wild gives unofficial0.5.','ridge'),('SC387','Steel Edge','1','Coniston Fells','NY2942400494',list(T.transform(329424,500494)),'V213;V214','Published ridge locator; exact technical start/end not pinpointed.','G1 source; some walking accounts describe easy hands-on ground.','ridge'),('SC388','Wetherlam Edge','1-','Coniston Fells','unknown',point('Wetherlam'),'V214;V226','Mapped Wetherlam summit is an onward landmark only. No reliable lower entry retained.','Secondary assessment belowG1; do not imply a verified formal guidebook grade.','ridge'),('SC389','Fleetwith Edge','1 (source-dependent)','Buttermere & Ennerdale','mapped footway',fl,'S36;V210;V212','Mapped Fleetwith Edge footway lower endpoint, not a surveyed start of technical moves. SecondaryNY205140 not adopted.','Secondary source labelsG1; WalkLakes describes steep rough walking/rock steps.','ridge')]
for sid,name,grade,area,gr,p,sources,role,variants,kind in adds:
 s=copy.deepcopy(base[0]);e,n=B.transform(*p);s.update(scramble_id=sid,name=name,grade=grade,guide='',area=area,height_gain_m=None,grid_reference=gr,source_id=sources,source_pdf_page='',source_confidence='Medium',geometry_confidence='Low',geometry_role=role,grid_resolution_m=100 if sid=='SC386'else None,grid_precision_note=role,environmental_exclusion=False,negative_quality_flag=False,coordinate_issue='Lower entry unknown; summit is onward landmark only; withheld start marker'if sid=='SC388'else'',easting=e,northing=n,longitude=p[0],latitude=p[1],quality_raw='',quality_stars=None,quality_display='not independently rated',quality_issue='No guidebook rating established',is_rock_climb=False,type='Scramble',circuits=[],guidebook='Source references; guide/page not established',source_url=src[sources.split(';')[-1]]['url'],alternative_names=[],grade_variants_note=variants,scramble_form=kind,location_role=role)
 base.append(s)
# Annotated source conflicts, not silent replacements.
byname={s['name']:s for s in base};byid={s['scramble_id']:s for s in base}
for name,note in [('Hall’s Fell Ridge','DatabaseNY323277 is near the summit. Additional published lower-entryNY3261027122 differs by about650m and has a different role; do not silently substitute.'),('Tarn Crag Gill','DatabaseG2 versus UK ScramblesG1. Online article also appears to call Stickle Tarn Angle Tarn near Pavey Ark.'),('Cam Crag Ridge','Approximate database start can be offset from the recorded corridor. Do not bend the recorded line to a lower-confidence source cell.')]:
 if name in byname:byname[name]['audit_note']=note
# Complete C logs using reliable entries and explicitly later landmarks; unknown exits stay absent.
def make_log(s,num,bname=None):
 a=[s['latitude'],s['longitude']];b=point(bname)if bname else None;b=[b[1],b[0]]if b else None
 return {'number':str(num),'pair':f'{num:02d}','name':s['name'],'grade':s['grade'],'quality':s['quality_display']or'unknown','height_gain_m':s['height_gain_m']or'', 'entry':a,'onward':b,'start_grid':s['grid_reference'],'onward_anchor_grid':'Mapped landmark; see source geometry'if b else'not established','entry_status':s.get('location_role')or s['grid_precision_note'],'onward_anchor':bname or'Exit/onward not established','onward_status':'Later named landmark, not a confirmed technical exit'if b else'No reliable exit/onward coordinate supplied','estimated_scramble_time':'not independently established','geometry_confidence':'Published/mapped locator only; no actual technical line','guidebook':s.get('guidebook','Guide source not established'),'guidebook_page':'unknown','online_description':s.get('source_url')or'https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf','anchor_distance_m':round(math.dist(B.transform(a[1],a[0]),B.transform(b[1],b[0])))if b else None}
clogs={'23': [('Steel Edge','Wetherlam')],'24':[('Fleetwith Edge','Fleetwith Pike')],'25':[('Warnscale Beck',None)],'26':[('Sourmilk Gill, Buttermere',None)],'27':[('Pisgah',None)],'28':[('Cockly Pike Ridge, Ill Crag','Ill Crag')],'29':[('Ill Crag South East Face','Ill Crag')]}
for r in R:
 if r['id']in clogs:r['logs']=[make_log(byname[n],i+1,b)for i,(n,b)in enumerate(clogs[r['id']])]
 r['max_grade']=max([l['grade'].split()[0]for l in r['logs']],key=lambda g:float(re.search(r'\d+',g)[0])if re.search(r'\d+',g)else 0,default='unknown')
 r['schema_version']='2.0';r['entity_type']='circuit';r['region_system']='Lake District discovery regions';r['geometry_status']='mixed supported/indicative'if r['segments']else'anchors only; no navigable circuit line';r['independent_gpx_status']='draft:geometry reviewed; source uncertainty remains'if r['gpx']else'not supplied:public example link'if r['decision']=='A'else'not supplied:evidence does not justify complete track';r['discovery_lines']=[]
 if not r['segments']:
  for l in r['logs']:
   if l.get('onward'):r['discovery_lines'].append({'coordinates':[[l['entry'][1],l['entry'][0]],[l['onward'][1],l['onward'][0]]],'grade':l['grade'],'role':'indicative planning connection','note':l['onward_status']})
# Blencathra:the original direct Sharp→summit chord cut the bend through Foule Crag.
# Retain a named Atkinson Pike onward anchor and an explicit summit continuation.
r=next(r for r in R if r['id']=='17');at=point('Atkinson Pike');top=point('Blencathra')
if at:
 for s in r['segments']:
  if s['attributes']['name'].startswith('Sharp Edge >'):
   s['points']=[s['points'][0],[*at,evalZ(at)],[*top,evalZ(top)]];s['attributes']['note']='INDICATIVE via mapped Atkinson Pike landmark then onward summit; not a direct climbing line or surveyed ridge. Source entry may be partway along the ridge.'
 # The long lower join can include hands-on ridge ground; never label it verified walking.
 for s in r['segments']:
  if s['attributes']['name']=='INDICATIVE access join'and math.dist(B.transform(*s['points'][0][:2]),B.transform(*s['points'][-1][:2]))>400:s['attributes'].update(name='INDICATIVE Scales approach / Sharp ridge access',grade='1',note='Long486m access connection may include technical ridge; source locator is not a confirmed beginning. Follow the published Sharp Edge approach and ridge, not this chord.')
 r['connection_review']='Published Hall’s ascent→Scales Tarn/eastern descent→Sharp ascent supports the two-ascent day. Hall’s entry discrepancy retained. Sharp access486m is an untraced ridge/approach connection, not verified walking. The upper connection bends at mapped Atkinson Pike before Blencathra; never follow the former direct face-cutting chord. Requires guide/map judgement.'
 r['development_status']='draft:long Sharp access connection requires route review before release';r['missing']+=' Sharp locator/first hands-on boundary and486m approach/ridge connection remain uncertain.'
# Source notes: short independent summaries supplement the existing published facts.
notes={
'Striding Edge':('V201;V202','Exposed Helvellyn arête, normally followed westwards with a short downclimb before the final rise. Bypass traces do not remove all consequences. Swirral is a separate descent choice, not a compulsory continuation.','ridge'),
'Swirral Edge':('V202;V203','A shorter rocky connection between the Helvellyn plateau and the Catstycam/Red Tarn col. Correctly identifying the upper departure matters. The stored coordinate is an upper-ridge locator, not a lower entry.','ridge'),
'Hall’s Fell Ridge':('V206;V225','Also called Narrow Edge. An ascent from Threlkeld reaches Hallsfell Top; Blease Fell and Doddick offer described walking returns. The additional lower entry and original near-summit locator are deliberately both retained.','ridge'),
'Sharp Edge':('V205;V223;V225','An exposed ridge above Scales Tarn leading into Foule Crag. Polished wet rock and the awkward step make conditions central; the apparent trace below the crest is not assumed to be a safe bypass.','ridge'),
'Jack’s Rake, Pavey Ark':('V207;V208','Diagonal crag scramble above Stickle Tarn. The summit is beyond the usual top-out; open ledges and wet sections remain consequential atG1. A published walking return uses the slopes between Pavey Ark and Harrison.','rake'),
'Tarn Crag Gill':('V209','Gill ascent with cascades and described side exits; narrow upper falls are condition dependent. DatabaseG2 conflicts with an onlineG1 account. Its upper wall/Spur/East Rib continuation needs the guide, not the article’s mistaken tarn name.','gill'),
'East Rib, Tarn Crag':('S01;V209','Published as a continuation above Tarn Crag Gill. The50m rib and later mapped Tarn Crag landmark are different endpoints; no precise rib top is stored.','rib'),
'The Spur, Tarn Crag':('S01;V209','An alternativeG2 crag objective above the gill, not another name for East Rib. Select a line from the topo rather than serially crossing between ribs on the same locator.','spur'),
'The Groove, Tarn Crag':('S01;V209','HarderG3 alternative on the same Tarn Crag sector. A common100m grid cell does not establish a shared entry, line or escape with The Spur.','groove'),
'Steel Edge':('V213;V214','Short rocky ridge approached from Tilberthwaite. Published G1 locator retained; a documented round continues to Wetherlam and descends its eastern edge. Wet rock can substantially change the moves.','ridge'),
'Wetherlam Edge':('V214;V226','Steep rocky edge between the summit area and Birk Fell Man. Some accounts put it belowG1; this is a source-dependent classification, not a formal new grade. Lower entry is not independently fixed.','ridge'),
'Fleetwith Edge':('V210;V212','Gatesgarth ascent via Low Raven Crag on a mapped footway. Rocky steps are described, but classification as aG1 scramble is source dependent. A secondary locator inconsistent with the mapped edge is rejected.','ridge'),
'Sourmilk Gill, Buttermere':('S01;V215','A2S technical watercourse objective, distinct from the stepped walking path alongside it and the Seathwaite gill. A walking route to Bleaberry Tarn does not verify the gill’s lower slabs or technical exit.','gill'),
'Warnscale Beck':('S01;V211','PublishedG2 watercourse objective. The nearby quarry path and access to Haystacks establish walking context, not the technical channel line or its exit. The planning circuit remains map/notes only.','gill'),
'Pisgah':('S01;S18;V219','Small scrambling objective beside Pillar Rock. High Man, Jordan Gap descents and Slab&Notch are separate technical climbing decisions. An approach past Robinson’s Cairn is not an assurance of simple access or retreat.','rock tower'),
'Cockly Pike Ridge, Ill Crag':('S01;V217','RemoteG1 objective in the upper Eskdale/Ill Crag setting. Keep its start and approach distinct from the neighbouring SE Face. Valley crossings and untraced upper access need detailed map/topo review.','ridge'),
'Ill Crag South East Face':('S01;V218','Advanced face objective with3(2) grade history. Published approach context from Calf Cove does not supply the actual face line. It is not theG1 Cockly Pike ridge or NW Combe route.','face'),
'The Bell':('V216;S01','A short rib on the lower Coniston slopes that can be a focused outing or part of a longer mountain day. Published entry/top points remain approximate in the field; unmapped bracken access is not a technical line.','rib')}
# Prioritise125, preserving geographical breadth and existing important logs.
priority_names=set(notes)|{l['name']for l in logs};eligible=[s for s in base if not s['is_rock_climb']and not s['environmental_exclusion']and not s['coordinate_issue']];score=lambda s:(100 if s['name']in priority_names else 0)+20*(s.get('quality_stars')or 0)
selected={s['scramble_id']:s for s in base if s['scramble_id']in['SC386','SC387','SC388','SC389']}
for area in sorted({s['area']for s in eligible}):
 for s in sorted([s for s in eligible if s['area']==area],key=score,reverse=True)[:12]:selected[s['scramble_id']]=s
for s in sorted(eligible,key=score,reverse=True):
 if len(selected)>=125:break
 selected[s['scramble_id']]=s
assert len(selected)==125
# Facts and coarse DEM context are stored separately. Aspect is not crag-face aspect or shelter.
def terrain(s):
 e,n=float(s['easting']),float(s['northing']);vals=[]
 for de,dn in[(0,0),(50,50),(0,100),(100,0),(100,100)]:
  row,col=dem.index(e+de,n+dn)
  if 0<=row<Z.shape[0]and 0<=col<Z.shape[1]and Z[row,col]>=0:vals.append(float(Z[row,col]))
 row,col=dem.index(e+50,n+50);sl=asp=None
 if 0<row<Z.shape[0]-1 and 0<col<Z.shape[1]-1:
  a=Z[row-1:row+2,col-1:col+2]
  if np.all(a>=0):
   de=(float(Z[row,col+1])-float(Z[row,col-1]))/100;dn=(float(Z[row-1,col])-float(Z[row+1,col]))/100;sl=round(math.degrees(math.atan(math.hypot(de,dn))),1)
   if math.hypot(de,dn)>.03:asp=round(math.degrees(math.atan2(-de,-dn))%360)
 return {'elevation_range_m':[round(min(vals)),round(max(vals))]if vals else None,'slope_degrees':sl,'terrain_aspect_degrees':asp,'status':'terrain-derived estimate','source_id':'S37','basis':'50m DEM samples over the published100m locator cell; point-precision source is not equivalent to surveyed ground','limitation':'Not cliff-face aspect, scramble slope, start altitude or a wind-shelter/suitability assessment.'}
dossiers=[]
for sid,s in selected.items():
 attached=[l for l in logs if l['name']==s['name']];newlogs=[(r,l)for r in R for l in r['logs']if l['name']==s['name']];ns=notes.get(s['name']);sources=(ns[0].split(';')if ns else[s['source_id']]);typed=ns[2]if ns else 'gill'if'Gill'in s['name']or'Beck'in s['name']else'ridge'if'Ridge'in s['name']else'buttress'if'Buttress'in s['name']else'slab'if'Slab'in s['name']else'unknown';type_status='source-described'if ns else'name-derived classification; not independently verified';d={'scramble_id':sid,'name':s['name'],'alternative_names':['Narrow Edge']if s['name']=='Hall’s Fell Ridge'else[],'grade':{'value':s['grade']or None,'status':'published fact'if s['grade']else'unknown','source_ids':[s['source_id']]},'quality':{'value':s['quality_display']or None,'status':'published rating'if s['quality_display']and s['quality_stars']is not None else'unknown'},'region':s['area'],'entry':{'grid':s['grid_reference'],'longitude':s['longitude'],'latitude':s['latitude'],'status':s.get('location_role')or s['grid_precision_note'],'source_ids':s['source_id']},'onward':{'status':'unknown:confirmed exit not established','anchors':[]},'height_gain_m':{'value':s['height_gain_m'],'status':'published approximate gain'if s['height_gain_m']is not None else'unknown'},'scramble_length_m':{'value':None,'status':'unknown:not inferred from entry-to-onward chord'},'approach_duration':{'value':None,'status':'unknown'},'scrambling_duration':{'value':None,'status':'unknown'},'rock_type':{'value':None,'status':'unknown:not assigned by regional assumption'},'crag_aspect':{'value':None,'status':'unknown:not inferred from DEM terrain aspect'},'terrain_context':terrain(s),'scramble_form':{'value':typed,'status':type_status},'description':ns[1]if ns else'Published start, grade and quality/gain facts are stored; an independent detailed route narrative has not yet been established. Consult the linked source/guide for technical ground.','description_status':'short independent source synthesis'if ns else'catalogue facts only; narrative research pending','exposure_commitment':{'value':attached[0]['exposure_commitment']if attached else None,'status':'existing circuit-source context'if attached else'unknown:not inferred from grade'},'escape':{'value':None,'status':'unknown:no on-route escape asserted'},'access':{'status':'Current restriction check required; existing exclusions remain binding','environmental_exclusion':s['environmental_exclusion'],'source_ids':['source-specific BMC RAD/FRCC; master access_checks.csv']},'sources':[{'source_id':i,'url':src[i]['url']if i in src else'https://filestore.cicerone.co.uk/assets/1046_scrambles-lake-district-database.pdf'}for i in sources],'associated_circuits':sorted(set(s.get('circuits',[])+[r['id']for r,l in newlogs])),'nearby':[],'audit_note':s.get('audit_note',''),'unknown_fields':['technical_line','confirmed_exit','scramble_length','rock_type','crag_face_aspect','current_access','on_route_escape']}
 for l in attached:d['onward']['anchors'].append({'name':l['onward_anchor'],'grid':l['onward_anchor_grid'],'status':l['onward_status']});d['scrambling_duration']={'value':l['estimated_scramble_time'],'status':'existing planning estimate, not observed duration'}
 for r,l in newlogs:
  if l.get('onward'):d['onward']['anchors'].append({'name':l['onward_anchor'],'grid':l['onward_anchor_grid'],'status':l['onward_status']})
 if d['onward']['anchors']:d['onward']['status']='Source-specific onward anchors; do not assume confirmed crag exits'
 if ns and s['name']=='Hall’s Fell Ridge':d['additional_published_entry']={'grid':'NY3261027122','source_id':'V206','status':'published lower technical entry; approximate field identification; original locator retained'};d['scrambling_duration']={'value':'1–1.5h','status':'published estimate V206; conditions/pace dependent'}
 for other in eligible:
  if other['scramble_id']==sid:continue
  dist=math.hypot(float(other['easting'])-float(s['easting']),float(other['northing'])-float(s['northing']))
  if dist<=1500:d['nearby'].append({'scramble_id':other['scramble_id'],'name':other['name'],'straight_distance_m':round(dist),'connection_status':'proximity only; intervening terrain/access not verified'})
 d['nearby']=sorted(d['nearby'],key=lambda x:x['straight_distance_m'])[:5];s['dossier']=d;s['scramble_form']=typed;s['circuits']=d['associated_circuits'];dossiers.append(d)
# Add links for every new route objective even where the record is outside the125 shortlist.
for s in base:
 s['circuits']=sorted(set(s.get('circuits',[])+[r['id']for r in R if any(l['name']==s['name']for l in r['logs'])]));s['entity_type']='scramble';s['schema_version']='2.0';s['country']='England';s['mountain_region']='Lake District'
allroutes=old+R
(V/'data/circuits.json').write_text(json.dumps(allroutes,ensure_ascii=False,separators=(',',':')));(V/'data/scrambles.json').write_text(json.dumps(base,ensure_ascii=False,separators=(',',':')));(V/'data/priority_dossiers.json').write_text(json.dumps(dossiers,ensure_ascii=False,indent=2));(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':allroutes,'scrambles':base},ensure_ascii=False,separators=(',',':'))+';');(V/'research/new_circuit_proposals.json').write_text(json.dumps(R,ensure_ascii=False,indent=2))
with(V/'research/priority_record_research_queue.csv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=['scramble_id','name','region','description_status','unknown_fields','sources']);w.writeheader();w.writerows({'scramble_id':d['scramble_id'],'name':d['name'],'region':d['region'],'description_status':d['description_status'],'unknown_fields':';'.join(d['unknown_fields']),'sources':';'.join(s['source_id']for s in d['sources'])}for d in dossiers)
(V/'research/stage_c_summary.json').write_text(json.dumps({'records':len(base),'new_records':4,'priority_dossiers':len(dossiers),'independent_short_syntheses':sum(d['description_status']=='short independent source synthesis'for d in dossiers),'existing_onward_anchor_context':sum(bool(d['onward']['anchors'])for d in dossiers),'complete_route_descriptions_claimed':False},indent=2))
print('Catalog',len(base),'circuit entries',sum(r['principal']for r in allroutes),'dossiers',len(dossiers),'short independent syntheses',sum(d['description_status']=='short independent source synthesis'for d in dossiers),'Atkinson',at)
