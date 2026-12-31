"""Isolated v2 proposals; reuses master OSM and user-provided project geometry."""
from pathlib import Path
import json,csv,math,re,copy
import numpy as np,networkx as nx,rasterio,gpxpy,gpxpy.gpx
from scipy.spatial import cKDTree
from pyproj import Transformer
from lxml import etree
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';A=V/'research';D=P/'Data';T=Transformer.from_crs(27700,4326,always_xy=True);B=Transformer.from_crs(4326,27700,always_xy=True)
old=json.load((V/'data/circuits.json').open());scr=json.load((V/'data/scrambles.json').open());parent=json.load((D/'planning_geometry.json').open());logs=list(csv.DictReader((D/'circuit_scrambling_log.csv').open()));osm=json.load((D/'open_data/osm_paths.json').open());coords={int(k):v for k,v in osm['nodes'].items()};xy={k:B.transform(*v)for k,v in coords.items()};G=nx.Graph();DEM=rasterio.open(D/'open_data/terrain50_lakes.tif');z=DEM.read(1);way_lookup={w['id']:w for w in osm['ways']}
for w in osm['ways']:
 t=w['tags'];name=t.get('name','').lower()
 if t.get('foot',t.get('access','yes'))in['no','private']or t.get('highway')in['motorway','trunk','primary']or t.get('construction')or t.get('climbing')or t.get('route')=='via_ferrata':continue
 if t.get('sac_scale')in['alpine_hiking','demanding_alpine_hiking','difficult_alpine_hiking']or any(n in name for n in['sharp edge','halls fell ridge','striding edge','swirral edge','easy gully','jacks rake',"jack's rake"]):continue
 for a,b in zip(w['nodes'][:-1],w['nodes'][1:]):
  a,b=int(a),int(b)
  if a==b:continue
  dist=math.dist(xy[a],xy[b]);cost=dist*(3 if t['highway']in['secondary','tertiary']else 1)
  if not G.has_edge(a,b)or cost<G[a][b]['weight']:G.add_edge(a,b,weight=cost,length=dist,way=w['id'])
G=G.subgraph(max(nx.connected_components(G),key=len)).copy();keys=list(G);tree=cKDTree([xy[k]for k in keys]);evidence=[];issues=[]
def elevation(p):
 x,y=B.transform(p[0],p[1]);row,col=DEM.index(x,y)
 return round(float(z[row,col]),1)if 0<=row<z.shape[0]and 0<=col<z.shape[1]and z[row,col]>=0 else None

def named(name):
 a=[p for p in osm['pois']if p['tags'].get('name','').casefold()==name.casefold()]
 if not a:raise KeyError(name)
 # This helper only resolves the distinct names explicitly used below.
 return [a[0]['lon'],a[0]['lat']]
def grid(e,n):return list(T.transform(e,n))
def rec(rid):return next(r for r in parent if r['id']==rid)
def log(rid,n):return next(l for l in logs if l['route_id']==rid and int(l['number'])==n)
def entry(l):return grid(float(l['entry_easting']),float(l['entry_northing']))
def onward(l):return grid(float(l['onward_easting']),float(l['onward_northing']))
def sc(name):return next(s for s in scr if s['name']==name)
def sp(name):s=sc(name);return [float(s['longitude']),float(s['latitude'])]
def seg(name,points,grade='walking',role='supported',sources='S36',conf='Medium',note=''):
 return {'attributes':{'name':name,'role':role,'grade':grade,'sources':sources,'confidence':conf,'note':note},'points':[[*p[:2],elevation(p)]for p in points]}
def gap(name,a,b,grade='walking',sources='',note=''):
 return seg(name,[a,b],grade,'INDICATIVE - not actual line',sources,'Low',note)
def walk(name,controls,rid):
 ns=[];out=[]
 for p in controls:
  dist,ix=tree.query(B.transform(*p));ns.append(keys[int(ix)])
  if dist>800:raise ValueError(f'{name}:mapped path is {dist:.0f}m from control')
 nodes=[]
 for a,b in zip(ns[:-1],ns[1:]):
  part=nx.shortest_path(G,a,b,weight='weight');nodes+=part if not nodes else part[1:]
 if len(nodes)<2:raise ValueError(name+':degenerate')
 ways=sorted({G[a][b]['way']for a,b in zip(nodes[:-1],nodes[1:])});out=seg(name,[coords[n]for n in nodes]);out['attributes']['osm_way_ids']=ways
 for i,p in enumerate(controls):
  j=ns[i];dist=math.dist(B.transform(*p),xy[j])
  if dist>150:issues.append({'route_id':rid,'issue':f'{name}:control {i+1} {dist:.0f}m from nearest mapped path','decision':'Access link remains indicative; needs individual terrain review.'})
 evidence.append({'route_id':rid,'section':name,'source_ids':'S36','evidence':'Existing licensed OSM pedestrian graph; excludes alpine/climbing/technical ridge lines. Published itinerary controls constrain the route.','osm_way_ids':';'.join(map(str,ways)),'status':'mapped walking corridor, not field-verified'})
 return out

def join(segs):
 out=[]
 for s in segs:
  if out:
   a,b=out[-1]['points'][-1][:2],s['points'][0][:2];dist=math.dist(B.transform(*a),B.transform(*b))
   if dist>1:out.append(gap('INDICATIVE access join',a,b,sources='S36; route description',note=f'{dist:.0f}m straight displacement; untraced access, not a physical instruction.'))
  out.append(s)
 return out

def mklog(num,name,grade,a,b,bname,src,entry_status='Published approximate start/search area',onward_status='Onward landmark only; actual technical exit unconfirmed',gain='',time='Not independently established'):
 e,n=B.transform(*a);ee,nn=B.transform(*b)
 return {'number':str(num),'pair':f'{num:02d}','name':name,'grade':grade,'quality':'not established','height_gain_m':gain,'entry':list(reversed(a)),'onward':list(reversed(b)),'start_grid':f'BNG {e:.0f},{n:.0f}','onward_anchor_grid':f'BNG {ee:.0f},{nn:.0f}','entry_status':entry_status,'onward_status':onward_status,'onward_anchor':bname,'estimated_scramble_time':time,'geometry_confidence':'Entry/onward anchors only; actual climbing line not supplied','guidebook':'See source references; exact guide page not established','guidebook_page':'unknown','online_description':src,'anchor_distance_m':round(math.dist((e,n),(ee,nn))), 'source_ids':src,'approach_information':'Use the described approach and source topo; indicative access joins are untraced.'}
def oldlog(rid,n,num=None):
 l=copy.deepcopy(log(rid,n));l['pair']=f'{num or n:02d}';l['number']=str(num or n);l['entry']=list(reversed(entry(l)));l['onward']=list(reversed(onward(l)));l['anchor_distance_m']=round(math.dist(B.transform(*entry(l)),B.transform(*onward(l))));return l

def route(rid,title,start,region,decision,objectives,notes,refs,km,ascent,hours,commitment,escape,segments=None,ls=None,hold=''):
 r=copy.deepcopy(old[0]);r.update(id=rid,name=title.replace('Scramble – ',''),title=title,public_title=title,principal=True,route_type='main',variant_type='principal',start=start,grid='See paired source locations',region=region,range_km=km,range_ascent=ascent,hours=hours,supported_section_km='',number_of_scrambles=len(objectives),scramble_sections_and_grades='; '.join(objectives),notes=notes,description=notes,full_description=notes,commitment=commitment,escape=escape,bypass='Use published walking alternatives; they do not count as completion of the scrambling objectives.',connection_review=hold or 'Source itinerary reviewed; indicative links retain unresolved technical terrain. Read each section note.',missing=hold or 'Exact technical lines and some exits are not surveyed; use source guide/topo.',need='Current access/conditions and route-specific topo.',seasonal_restrictions='Summer dry-rock planning. Recheck BMC RAD/FRCC; no blanket access clearance.',gpx='',pdf='',planning_gpx_file='',gpx_file='',komoot_url='',sharing_note='No personal Komoot upload. Independent planning files only.',profiles=[],logs=ls or [],segments=join(segments)if segments else [],options=[],decision=decision,development_status='draft:pending map/terrain QA' if decision=='B' else 'public-link example; scope differs'if decision=='A'else 'map/description only; not GPX-ready',source_ids=';'.join(refs),activity='scrambling',schema_version='2.0',mountain_region='Lake District',country='England',subregion=region,max_grade=max((x['grade'].split()[0]for x in ls or []),default='unknown'),start_finish_longitude=None,start_finish_latitude=None)
 r['description']=title+'\n\n'+notes+'\n\nOrder: '+r['scramble_sections_and_grades']+'. Start: '+start+'. Planning range '+km+'km / '+ascent+'m / '+hours+'h; estimates, not measured complete totals. '+commitment+' Escape: '+escape+'\n\n'+r['connection_review']+'\n\nNo actual climbing line is invented; straight links are indicative only. Consult published descriptions/topos and current access.'
 if r['segments']:
  r['supported_section_km']=round(sum(sum(math.dist(B.transform(*a[:2]),B.transform(*b[:2]))for a,b in zip(s['points'][:-1],s['points'][1:]))for s in r['segments']if s['attributes']['role']=='supported')/1000,3);r['start_finish_longitude'],r['start_finish_latitude']=r['segments'][0]['points'][0][:2]
  r['supported_geometry_note']='Mapped/user-provided supported corridors only; indicative access and technical terrain excluded.'
 new.append(r);return r
new=[]
# 16: link rather than duplicate someone else’s recorded track.
a=sp('Striding Edge');b=named('Helvellyn');sw=grid(334200,515300);cat=named('Catstycam')
r=route('16','Scramble – Striding Edge G1 + Swirral Edge G1 – Helvellyn','Glenridding / published NY387169','Northern and eastern fells','A',['Striding Edge [1- / commonly1]','Swirral Edge [1; unofficial0.5 source]'],'Ascend Striding Edge to Helvellyn, then descend Swirral Edge to the Red Tarn col and return to Glenridding. Catstycam is optional. The existing public activity includes an extra Red Tarn/photo detour and was recorded in wintry conditions; its14.1km/3:48 is not the standard summer itinerary or an expected scrambling time. The official visitor-board summer round gives12.4km/820m/5–6h.',['V201','V202','V203','V204','V224'],'12-15','800-1000','5-8','Exposed high ridges, polished/downclimb terrain; wet/wind/snow radically change difficulty.','Before commitment return to Glenridding. A walking return north from Helvellyn is described by BMC; do not improvise a descent of the steep east face.',ls=[mklog(1,'Striding Edge','1',a,b,'Helvellyn summit','https://www.thebmc.co.uk/en/how-to-scramble-striding-edge'),mklog(2,'Swirral Edge descent','1',sw,cat,'Catstycam / later ridge landmark','https://www.visitlakedistrict.com/things-to-do/helvellyn-via-striding-edge-and-swirral-edge-p1222031',onward_status='Later summit beyond the Red Tarn col, not the end of the rocky descent')],hold='Public activity’s objectives/sequence confirmed signed out via waypoints and publisher. Exact geometry not fully visualised; treat as a public example, not exact equivalence or sole navigation evidence. No third-party GPX copied.')
r['komoot_url']='https://www.komoot.com/tour/726073603';r['sharing_note']='Existing third-party public activity; link only. No account mutation or geometry redistribution.'
# 17: walking portions constrained by independently published two-ascent sequence.
try:
 st=grid(332200,525400);hall=grid(332610,527122);top=named('Blencathra');sharp=sp('Sharp Edge');blease=named('Blease Fell');scales=grid(333000,528100)
 ss=[walk('Threlkeld > Hall’s Fell lower approach',[st,hall],'17'),gap('Hall’s Fell lower published entry > Blencathra summit',hall,top,'1','V206;V225','Ridge connection; actual technical start/line untraced. Source original database locates near the summit, not this lower entry.'),walk('Summit > eastern path > Scales Tarn approach',[top,grid(333250,527900),scales,sharp],'17'),gap('Sharp Edge > Foule Crag > Blencathra onward summit',sharp,top,'1','V205;V225','Includes Sharp Edge/Foule Crag and onward summit walk, not all continuous scrambling.'),walk('Blencathra > Blease Fell > Threlkeld',[top,blease,st],'17')]
 route('17','Scramble – Hall’s Fell Ridge G1 + Sharp Edge G1 – Blencathra','Threlkeld (NY322254)','Northern and eastern fells','B',['Hall’s Fell Ridge ascent [1- /1]','Sharp Edge ascent [1]'],'Climb Hall’s Fell first, walk down the east side toward Scales Tarn, then ascend Sharp Edge/Foule Crag and return via the published Blease Fell walking alternative. This avoids making either technical ridge a compulsory descent. Eastern walking controls require map review against the published outing.',['V205','V206','V225'],'12-16','1200-1600','7-10','High exposure on Sharp Edge; G1 does not mean low consequence. Wet polished rock and wind are significant.','Retreat before either ridge; use published walking descents. Never use the false path below Sharp Edge as an escape.',ss,[mklog(1,'Hall’s Fell Ridge','1',hall,top,'Blencathra summit','https://grade1scrambler.org/2026/05/29/halls-fell-ridge/',entry_status='Additional published point NY3261027122; approximate field identification; original database locator retained separately',time='1–1.5h published estimate'),mklog(2,'Sharp Edge','1',sharp,top,'Blencathra summit beyond Foule Crag','https://www.mudandroutes.com/routes/sharp-edge-scramble-up-blencathra/')])
except Exception as e:issues.append({'route_id':'17','issue':str(e),'decision':'Withhold GPX; retain researched route proposal until approach/continuation resolved.'})
# 18 and19: source-supported walking paths; explicit Easy Gully exclusion.
st=rec('13')['segments'][0]['points'][0][:2];tarn=onward(log('13',1));jl=oldlog('13',3,1);je=entry(jl);jb=onward(jl)
common_return=walk('Pavey Ark > walking slopes between Harrison/Pavey > Stickle Tarn > valley',[jb,tarn,st],'18')
ss=[walk('New Dungeon Ghyll > Stickle Tarn > Jack’s entry',[st,tarn,je],'18'),gap('Jack’s Rake entry > Pavey Ark onward summit',je,jb,'1','V207;V208','Short chord, not actual rake length; exact top-out lies before later summit.'),common_return]
route('18','Scramble – Jack’s Rake G1 – Pavey Ark short circuit','New Dungeon Ghyll','Langdale','B',['Jack’s Rake [1]'],'A focused outing via Stickle Ghyll’s walking path and Stickle Tarn, ascending Jack’s Rake and returning on the walking slopes between Pavey Ark and Harrison Stickle. Easy Gully is excluded from automatic walking geometry; no chockstone downclimb is required.',['V207','V208'],'5-8','550-800','3-5','Exposed rake with consequential falls; frequently wet; no easy mid-rake escape verified.','Return beside Stickle Ghyll before committing. After topping out use the published walking return; do not reverse the rake by default.',ss,[jl])
gill=sp('Tarn Crag Gill');rib=sp('East Rib, Tarn Crag');tc=[-3.0968607,54.4585277];a=mklog(1,'Tarn Crag Gill','2',gill,rib,'East Rib published start / next objective','https://www.ukscrambles.com/lake-district-scrambles/tarn-crag-gill-scramble/',onward_status='Next objective locator; stone-wall gill exit not pinpointed');b=mklog(2,'East Rib, Tarn Crag','2',rib,tc,'Mapped Tarn Crag (Langdale) landmark','https://www.ukscrambles.com/lake-district-scrambles/tarn-crag-gill-scramble/');c=oldlog('13',3,3)
ss=[walk('Valley > Tarn Crag Gill approach',[st,gill],'19'),gap('Tarn Crag Gill > East Rib approach',gill,rib,'2','V209;S01','Combined gill and short onward access; exact gill exit unlocated.'),gap('East Rib > mapped Tarn Crag onward landmark',rib,tc,'2','V209;S01','Landmark is beyond the50m rib, not its confirmed top.'),walk('Tarn Crag > Stickle Tarn > Jack’s Rake approach',[tc,tarn,je],'19'),gap('Jack’s Rake > Pavey Ark onward summit',je,jb,'1','V208'),copy.deepcopy(common_return)]
route('19','Scramble – Tarn Crag Gill G2 + East Rib G2 + Jack’s Rake G1 – Langdale','New Dungeon Ghyll','Langdale','B',['Tarn Crag Gill [2 / online1]','East Rib, Tarn Crag [2]','Jack’s Rake [1]'],'Link the gill, the published natural continuation up East Rib, then cross to Stickle Tarn and ascend Jack’s Rake. Default grade follows the database2 rather than the online gill grade1. The source article’s ‘Angle Tarn’ wording near Pavey Ark is not reused as a location:the relevant waterbody is Stickle Tarn.',['V208','V209','S01'],'7-10','800-1100','6-9','Wet gill plus exposed crag/rake; linked grades do not imply an all-weather day.','Gill exit to the wall-side path is described but steep; return to valley before upper-crag commitment. Walking return from Pavey Ark as18.',ss,[a,b,c])
# 20: keep existing approved project corridors, shorten the mountain extension.
cg=rec('07');ss=copy.deepcopy(cg['segments'][:4]);ss.append(walk('Rosthwaite Fell > mapped northern return > Stonethwaite',[ss[-1]['points'][-1][:2],cg['segments'][0]['points'][0][:2]],'20'))
route('20','Scramble – Cam Crag Ridge G2 – short Rosthwaite Fell round','Stonethwaite','Borrowdale','B',['Cam Crag Ridge [2 (3 variants)]'],'Keep the existing project approach/ridge corridor and finish over Rosthwaite Fell with a mapped return to Stonethwaite. This omits the long, complex Glaramara extension. The technical corridor is reused from the already authorised master project, not a newly fetched third-party track.',['S21','S22','S52','S53'],'7-10','650-950','4-7','Exposed ridge and rough plateau; harder crest variants not implied by the G2 corridor.','Published easier moves on parts of the left side are not a guaranteed continuous escape. Use the mapped northern fell return after topping out.',ss,[oldlog('07',1)])
# 21: existing short Bell anchors plus mapped return.
bg=rec('01');ss=copy.deepcopy(bg['segments'][:4]);ss.append(walk('Bell onward mapped path > Walna Scar',[ss[-1]['points'][-1][:2],bg['segments'][0]['points'][0][:2]],'21'))
route('21','Scramble – The Bell G1 – short Coniston rib circuit','Walna Scar','Coniston Fells','B',['The Bell [1]'],'A short lower-fell outing centred on the Bell rib. Retain the published approach and top anchors, then return to Walna Scar on the mapped path. The source approach-to-entry gap is explicit; it does not define a traversing line through the bracken.',['V216','S01','S49'],'3-5','150-350','1.5-3','Short does not remove exposed moves or wet/boggy approach terrain.','Return before the rib or use the described walking path after the top; no invented on-crag escape.',ss,[oldlog('01',1)])
# 22: omit Bell/Brim/Dow; keep Low Water scrambling objective.
l=oldlog('01',2,1);a,b=entry(l),onward(l);st=bg['segments'][0]['points'][0][:2];om=named('Old Man of Coniston') if any(p['tags'].get('name')=='Old Man of Coniston'for p in osm['pois'])else named('The Old Man of Coniston')
ss=[walk('Walna Scar > mapped Low Water approach',[st,a],'22'),gap('Low Water Beck > Low Water outlet onward',a,b,'3 (3S)','S05;S01','Actual fall/slab choices and finish untraced;3S start remains optional.'),walk('Low Water outlet > Old Man > tourist path > Walna Scar',[b,om,st],'22')]
route('22','Scramble – Low Water Beck G3 – Old Man of Coniston short round','Walna Scar','Coniston Fells','B',['Low Water Beck [3 (3S alternative)]'],'Approach the published beck entry without adding the Bell, ascend the established scramble and continue by the Low Water/Old Man paths. Return by the tourist path. The3S variation is not silently included or reduced to G3.',['S05','S01'],'6-9','650-950','4-7','Wet gill/slabs and serious direct option; lower mileage does not make it an introductory circuit.','Use the normal Low Water paths before commitment; technical escape not mapped.',ss,[l])
# 23–29: researched planning-only combinations; no fake GPX exports.
C=[
('23','Scramble – Steel Edge G1 + Wetherlam Edge G1− – Wetherlam','Tilberthwaite','Coniston Fells',['Steel Edge [1]','Wetherlam Edge [below1 / easy scrambling]'],['V213','V214','V226'],'Published round ascends Steel Edge and descends Wetherlam Edge. Steep wet rock and route choice matter. Steel locator is published; precise technical boundaries and Wetherlam descent controls need map/topo review before a useful independent GPX.','8-11','650-950','4-6'),
('24','Scramble – Fleetwith Edge G1 (source-dependent) – Fleetwith Pike','Gatesgarth','Buttermere & Ennerdale',['Fleetwith Edge [easy scrambling; secondaryG1]'],['V210','V211','V212'],'The Gatesgarth/Low Raven Crag ascent and return through Dubs/upper Warnscale is documented. Secondary source locatorNY205140 does not agree well with the mapped north-west edge and is not adopted as an entry. Use the named OSM footway/WalkLakes itinerary for further review; no precise entry fabricated.','6-9','600-800','3-5'),
('25','Scramble – Warnscale Beck G2 – Haystacks planning circuit','Gatesgarth','Buttermere & Ennerdale',['Warnscale Beck [2]'],['S01','V211'],'The300m gill objective is published; adjacent quarry paths and the Haystacks/Scarth Gap walking circuit are independently described. A path beside Warnscale Beck is not the beck scramble. Exact gill exit, intervening ground and water crossings remain unverified, so no complete GPX is issued.','8-12','700-1000','5-8'),
('26','Scramble – Sourmilk Gill G2S – Buttermere and High Stile plan','Buttermere village','Buttermere & Ennerdale',['Sourmilk Gill, Buttermere [2S]'],['S01','V215'],'Distinguish this gill from Seathwaite Sourmilk. Published walking paths reach Bleaberry Tarn and the High Stile range, but they do not establish the slippery lower slabs or technical gill exit. The2S grade and serious wet-rock commitment remain; no bad-weather recommendation or continuous track is made.','11-15','1000-1400','7-10'),
('27','Scramble – Pisgah G1 – Pillar Rock approach (High Man excluded)','Wasdale Head','Wasdale',['Pisgah [1]'],['S01','S18','V219'],'A mountaineering approach via Black Sail/High Level Route and Robinson’s Cairn is documented. Pisgah is separate from High Man. Shamrock Traverse and loose downclimbs are consequential; Slab&Notch and Jordan Gap manoeuvres belong to a separate roped climbing objective. Exact Pisgah entry/exit and the complete return need guide review; no High Man line or default summit waypoint.','15-20','1200-1700','8-12'),
('28','Scramble – Cockly Pike Ridge G1 – Ill Crag and Scafell Pike plan','Brotherilkeld','Eskdale',['Cockly Pike Ridge, Ill Crag [1]'],['S01','V217'],'The remote Eskdale/Great Moss approach and Ill Crag objective are independently described. Published lower entry NY228070 is distinct from the Grade3 SE Face. River crossings, approach off the valley path and ridge top-out need detailed source/topo review. Proposed return via the existing reviewed Little Narrowcove walking corridor is not proof of the intervening access.','19-24','1300-1800','9-13'),
('29','Scramble – Ill Crag SE Face G3 – advanced Langdale plan','Old Dungeon Ghyll','Langdale',['Ill Crag South East Face [3 (2)]'],['S01','V218'],'Approach via Esk Hause/Calf Cove context is documented, but the SE Face line and lower access are not supplied as geometry. Keep this advanced objective distinct from G1 Cockly Pike and the short NW Combe route. Broad Stand is not a connecting scramble. No forced technical track or continuous GPX.','17-23','1300-1800','9-13')]
for rid,title,start,region,objs,refs,note,km,asc,hours in C:
 route(rid,title,start,region,'C',objs,note,refs,km,asc,hours,'Commitment depends on the specified technical line; consult guide/topo and current conditions.','Not established at section level; retreat before technical commitment and use only a described walking return.',hold=note)
# Export B proposals only; each file contains one track with separate role-tagged segments.
manifest=[]
for r in new:
 if r['decision']!='B':continue
 g=gpxpy.gpx.GPX();g.name=r['title'];g.description=r['description'];g.creator='Lake District Scrambling Atlas v2 development';g.nsmap['atlas']='https://solamadeus.github.io/lake-district-scrambling/schema/2';g.link='https://solamadeus.github.io/lake-district-scrambling/#circuit='+r['id'];tr=gpxpy.gpx.GPXTrack(name=r['title'],description=r['description']);g.tracks.append(tr)
 for i,s in enumerate(r['segments'],1):
  ts=gpxpy.gpx.GPXTrackSegment();tr.segments.append(ts);tag=etree.Element('{https://solamadeus.github.io/lake-district-scrambling/schema/2}section');
  for k in ['role','name','grade','sources','confidence','note']:tag.set(k,str(s['attributes'].get(k,'')))
  ts.extensions.append(tag)
  for p in s['points']:ts.points.append(gpxpy.gpx.GPXTrackPoint(p[1],p[0],elevation=p[2]))
 for l in r['logs']:
  for role,coord in [('A',l['entry']),('B',l['onward'])]:g.waypoints.append(gpxpy.gpx.GPXWaypoint(coord[0],coord[1],name=l['pair']+role+' '+(l['name']+' ENTRY'if role=='A'else l['onward_anchor']+' ONWARD'),description=l['entry_status']if role=='A'else l['onward_status']))
 file='gpx/'+r['id']+'_Scrambling_Circuit_v2_DRAFT.gpx';(V/file).write_text(g.to_xml());r['gpx']=file;r['planning_gpx_file']=file;g2=gpxpy.parse((V/file).read_text());assert len(g2.tracks)==1 and len(g2.tracks[0].segments)==len(r['segments']);lengths=[(s['attributes']['role'],sum(math.dist(B.transform(*a[:2]),B.transform(*b[:2]))for a,b in zip(s['points'][:-1],s['points'][1:])))for s in r['segments']];manifest.append({'route_id':r['id'],'file':file,'segments':len(r['segments']),'supported_km':r['supported_section_km'],'indicative_chord_km':round(sum(d for role,d in lengths if role!='supported')/1000,3),'longest_indicative_m':round(max([d for role,d in lengths if role!='supported']or[0])),'validation':'XML/segment roles pass; geographical map QA pending','third_party_gpx_fetched':'no','komoot_upload':'not authorised; not performed'})
for name,rows in [('new_gpx_manifest.csv',manifest),('route_evidence_register.csv',evidence),('route_geometry_issues.csv',issues)]:
 if rows:
  with(A/name).open('w')as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(A/'new_circuit_proposals.json').write_text(json.dumps(new,ensure_ascii=False,indent=2));(A/'walking_leg_review.json').write_text(json.dumps([{'route_id':r['id'],'legs':[s for s in r['segments']if s['attributes']['role']=='supported']}for r in new if r['segments']],ensure_ascii=False))
print('New entries',len(new),'decisions',[(r['id'],r['decision'],r['supported_section_km'])for r in new]);print('Issues',issues)
