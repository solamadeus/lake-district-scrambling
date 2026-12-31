from pathlib import Path
import json,math,re,html,collections,csv
import geopandas as gpd
from shapely.geometry import box
from pyproj import Transformer
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';TMP=Path('work/v2_pdf');TMP.mkdir(exist_ok=True);R=json.loads((V/'data/circuits.json').read_text());NEW=[r for r in R if r.get('decision')];B=Transformer.from_crs(4326,27700,always_xy=True);ctx=gpd.read_file(P/'Data/open_data/topographic_context.gpkg');cont=gpd.read_file(P/'Data/open_data/terrain50_contours.gpkg',layer='contours_10m');OUT=V/'downloads/v2_circuits';OUT.mkdir(exist_ok=True);W,H=A4;ink='#203e44';paper='#fbf8ef';measure=[]
def plain(s):
 return str(s or '').replace('−','-').replace('–','-').replace('—','-').replace('→',' > ').replace('’',"'").replace('©','(c)')
def E(s):return html.escape(plain(s),quote=True)
def col(g):return '#c43e39'if re.search('3S|^M|^D|VD',str(g))else '#c77521'if str(g).startswith('3')else '#236fac'if str(g).startswith('2')else '#238554'if str(g).startswith('1')else '#425e63'
def p(c,s,x,y,w,size=9,bold=False):
 q=Paragraph(s,ParagraphStyle('a',fontName='Helvetica-Bold'if bold else'Helvetica',fontSize=size,leading=size*1.3,textColor=HexColor(ink)));_,h=q.wrap(w,1000);q.drawOn(c,x,y-h);return y-h-7

def base(c,label,page):
 c.setFillColor(HexColor(paper));c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColor(HexColor(ink));c.setFont('Helvetica-Bold',9);c.drawString(32,H-26,'LAKE DISTRICT / V2 DEVELOPMENT REVIEW');c.setFont('Helvetica',8);c.drawRightString(W-32,H-26,label);c.drawString(32,18,'Planning evidence only - guidebook/topo, conditions and mountain judgement required.');c.drawRightString(W-32,18,str(page))
def points(r):return [B.transform(*p[:2])for s in r['segments']for p in s['points']]+[B.transform(p[1],p[0])for l in r['logs']for p in [l.get('entry'),l.get('onward')]if p]
def map_image(r):
 cached=TMP/f'{r["id"]}_map.png'
 if cached.exists():return cached
 pts=points(r);xs,ys=zip(*pts);w=max(max(xs)-min(xs)+900,max(ys)-min(ys)+900,2000);cx=(max(xs)+min(xs))/2;cy=(max(ys)+min(ys))/2;b=(cx-w/2,cy-w/2,cx+w/2,cy+w/2);fig,ax=plt.subplots(figsize=(7,7));fig.patch.set_facecolor(paper);ax.set_facecolor(paper);q=ctx.iloc[ctx.sindex.query(box(*b),predicate='intersects')];ct=cont.iloc[cont.sindex.query(box(*b),predicate='intersects')];ct[~ct.is_index].plot(ax=ax,color='#c5b29d',linewidth=.25);ct[ct.is_index].plot(ax=ax,color='#ac8d69',linewidth=.5)
 for kinds,color,fc in [(['water'],'#7eafba','#c8e3e7'),(['wood','forest'],'#bdc9ad','#e3e9d8')]:
  a=q[q.kind.isin(kinds)&q.geom_type.isin(['Polygon','MultiPolygon'])]
  if len(a):a.plot(ax=ax,edgecolor=color,facecolor=fc,linewidth=.3)
 for kinds,color,lw,ls in [(['stream','river'],'#8bbcc6',.4,'-'),(['path'],'#8d8478',.5,'--'),(['road'],'#b2a898',.6,'-')]:
  a=q[q.kind.isin(kinds)&q.geom_type.isin(['LineString','MultiLineString'])]
  if len(a):a.plot(ax=ax,color=color,linewidth=lw,linestyle=ls)
 for s in r['segments']:
  pp=[B.transform(*p[:2])for p in s['points']];ind=s['attributes']['role']!='supported';cc=col(s['attributes']['grade']);ax.plot(*zip(*pp),c=cc,lw=1 if ind else 1.8,ls=(0,(3,4))if ind else'-',zorder=8)
  if len(pp)>1:
   i=max(1,len(pp)//2);a=pp[i-1];d=pp[i];dx,dy=d[0]-a[0],d[1]-a[1];m=math.hypot(dx,dy)
   if m>0:
    mid=((a[0]+d[0])/2,(a[1]+d[1])/2);delta=w*.022;ax.annotate('',xy=(mid[0]+dx/m*delta,mid[1]+dy/m*delta),xytext=mid,arrowprops=dict(arrowstyle='->',lw=.8,color=cc),zorder=9)
 for d in r.get('discovery_lines',[]):pp=[B.transform(*p[:2])for p in d['coordinates']];ax.plot(*zip(*pp),c=col(d['grade']),lw=.8,ls=(0,(2,5)),zorder=8)
 used=[]
 for l in r['logs']:
  for role,pp in [('A',l.get('entry')),('B',l.get('onward'))]:
   if not pp:continue
   x,y=B.transform(pp[1],pp[0]);cc=col(l['grade']);ax.scatter(x,y,s=23,facecolor=cc if role=='A'else paper,edgecolor=cc,lw=1,zorder=10)
   for dx,dy in [(10,12),(10,-20),(-35,12),(-35,-20),(10,28),(-35,28),(10,-35)]:
    xx,yy=x+dx*w/500,y+dy*w/500
    if not any(math.hypot(xx-a,yy-b)<w*.075 for a,b in used):break
   used.append((xx,yy));ax.annotate(l['pair']+role,(x,y),xytext=(dx,dy),textcoords='offset points',fontsize=8,fontweight='bold',color=cc,bbox=dict(fc=paper,ec=cc,boxstyle='round,pad=.2',lw=.5),arrowprops=dict(arrowstyle='-',color=cc,lw=.5),zorder=12)
 names=q[(q.geom_type=='Point')&q.kind.isin(['peak','village','hamlet'])&q.name.ne('')]
 for n in names.itertuples():
  if any(math.hypot(n.geometry.x-a,n.geometry.y-b)<w*.055 for a,b in used):continue
  ax.text(n.geometry.x,n.geometry.y,plain(n.name),fontsize=6.5,color='#405d54',bbox=dict(fc=paper,ec='none',alpha=.6,pad=.2))
 if r['segments']:
  x,y=B.transform(*r['segments'][0]['points'][0][:2]);ax.scatter(x,y,marker='s',s=20,c=ink,zorder=11);ax.annotate('S/F',(x,y),xytext=(5,-13),textcoords='offset points',fontsize=8,color=ink,zorder=11)
 bar=500 if w<6000 else 1000;bx=b[0]+w*.06;by=b[1]+w*.055;ax.plot([bx,bx+bar],[by,by],c=ink,lw=2);ax.text(bx,by+w*.014,f'{bar}m',fontsize=7,bbox=dict(fc=paper,ec='none',pad=.4));ax.annotate('N',(b[2]-w*.06,b[3]-w*.04),xytext=(b[2]-w*.06,b[3]-w*.12),arrowprops=dict(arrowstyle='->',color=ink),ha='center',fontsize=8);ax.set_xlim(b[0],b[2]);ax.set_ylim(b[1],b[3]);ax.set_aspect('equal');ax.set_axis_off();fig.subplots_adjust(0,0,1,1);out=TMP/f'{r["id"]}_map.png';fig.savefig(out,dpi=180);plt.close(fig);return out
for r in NEW:
 rid=r['id'];f=OUT/f'{rid}_Review_Field_Sheet.pdf';c=canvas.Canvas(str(f),pagesize=A4,pageCompression=1);c.setTitle(r['title']+' / development review');base(c,rid+' / map',1);y=p(c,E(r['title']),32,H-47,W-64,16,True);y=p(c,E(r['range_km'])+' km | '+E(r['range_ascent'])+'m ascent | '+E(r['hours'])+'h - whole-day planning estimates',32,y,W-64,9);y=p(c,'<b>'+r['decision']+' / '+E(r['development_status'])+'</b>',32,y,W-64,9);img=map_image(r);mh=min(485,y-185);c.drawImage(str(img),(W-mh)/2,y-mh,width=mh,height=mh);y-=mh+12;y=p(c,'Solid:source-supported corridors. Thin dashed grade colours:indicative connections only, never actual climbing lines. Filled A:source entry. Open B:onward landmark, not necessarily a technical exit. Arrows:intended travel. S/F:GPX endpoints.',32,y,W-64,8);y=p(c,'<b>G1 green | G2 blue | G3 ochre | 3S/climbing red.</b> '+('Source locations only; no complete circuit line or independent GPX.'if not r['segments']else 'Supported geometry '+str(r['supported_section_km'])+'km excludes all indicative sections.'),32,y,W-64,8);p(c,'Contains OS data (c) Crown copyright/database right2026 (OGLv3); (c) OpenStreetMap contributors (ODbL). Actual10m contours; terrain context, not a technical topo.',32,y,W-64,7);c.showPage();base(c,rid+' / ordered log',2);y=p(c,E(r['title']),32,H-47,W-64,15,True)
 for l in r['logs']:
  y=p(c,'<font color="'+col(l['grade'])+'"><b>'+l['pair']+' / '+E(l['name'])+' ['+E(l['grade'])+']</b></font> | '+E(l['quality'])+' | published gain '+E(l['height_gain_m']or'unknown')+'m',32,y,W-64,11)
  y=p(c,'<b>'+l['pair']+'A entry:</b> '+E(l['start_grid'])+'. '+E(l['entry_status'])+'<br/><b>'+l['pair']+'B onward:</b> '+E(l['onward_anchor'])+' / '+E(l['onward_anchor_grid'])+'. '+E(l['onward_status']),32,y,W-64,10)
  y=p(c,'<b>Time:</b> '+E(l['estimated_scramble_time'])+'. <b>Guide:</b> '+E(l['guidebook'])+' p'+E(l['guidebook_page'])+'. <link href="'+E(l['online_description'])+'" color="#176c72">Published description</link><br/><b>Geometry:</b> '+E(l['geometry_confidence'])+'. Entry-to-onward displacement '+E(l['anchor_distance_m']if l.get('anchor_distance_m')is not None else'unknown')+'m, not scramble length.',32,y,W-64,9.5)
 for title,text in [('Connection / approach and return review',r['connection_review']),('Exposure and commitment',r['commitment']),('Retreat / missing evidence',r['escape']+' '+r['missing'])]:
  y=p(c,'<b>'+title+':</b> '+E(text),32,y,W-64,10)
 links=' · '.join('<link href="'+E(s['url'])+'" color="#176c72">'+E(s['source_id']+' '+s['title'])+'</link>'for s in r.get('source_references',[]));y=p(c,'<b>Evidence:</b> '+links,32,y,W-64,8)
 resources='<link href="../../index.html#circuit='+rid+'">Review website (relative/offline)</link>'
 if r['gpx']:resources+=' | <link href="../../'+E(r['gpx'])+'">One draft GPX (relative/offline)</link>'
 if r['komoot_url']:resources+=' | <link href="'+E(r['komoot_url'])+'">Existing public Komoot example</link>'
 y=p(c,resources,32,y,W-64,9);y=p(c,'New circuit IDs and relative review links are not live on production until an approved release. Serve the review folder locally for website links. No personal Komoot uploads. Recheck BMC RAD/FRCC; summer grades do not describe winter conditions.',32,y,W-64,8)
 if r.get('profiles')and y>230:
  fig,ax=plt.subplots(figsize=(7,1.6));fig.patch.set_facecolor(paper);ax.set_facecolor(paper);offset=0
  for prof in r['profiles']:
   pp=prof['_profile']
   if not pp:continue
   ax.plot([x[0]+offset for x in pp],[x[1]for x in pp],lw=1,c=col(prof['grade']));offset+=pp[-1][0]+.15
  ax.set_xlabel('Supported-piece km; gaps symbolic (unknown distance omitted)',fontsize=7);ax.set_ylabel('DEM m',fontsize=7);ax.tick_params(labelsize=7);ax.grid(alpha=.2);fig.tight_layout();pf=TMP/f'{rid}_profile.png';fig.savefig(pf,dpi=150);plt.close(fig);c.drawImage(str(pf),32,y-140,width=W-64,height=121);y-=148;p(c,'Profile uses supported sections only; unknown technical terrain and its ascent are omitted. OS Terrain50 DEM estimates, not measured elevations.',32,y,W-64,8)
 if y<40:raise RuntimeError(f'{rid} text overflow {y}')
 measure.append({'id':rid,'log_bottom_y':round(y),'pages':2,'map_review':'rendered; visual review pending'});c.save();r['review_pdf']='downloads/v2_circuits/'+f.name
# Concise four-page overview: map/status,15 rows,15 rows,limitations/resources.
f=V/'downloads/Lake_District_V2_Review_Overview.pdf';c=canvas.Canvas(str(f),pagesize=A4,pageCompression=1);base(c,'30 circuit entries /389 records',1);y=p(c,'Lake District<br/>Scrambling discovery v2',32,H-58,W-64,27,True);y=p(c,'Development review - no merge or publication yet',32,y,W-64,13);y=p(c,'30 principal entries =16 retained circuits +6 independent draft GPXs +1 public activity example +7 map/notes-only plans. 125 priority dossiers include18 new short source syntheses; the remainder need narrative research.',32,y,W-64,11)
# Scalable regional locator overview, no invented circuit geometry.
fig,ax=plt.subplots(figsize=(7,5));fig.patch.set_facecolor(paper);ax.set_facecolor(paper)
locs=[]
for r in R:
 if not r['principal']:continue
 a=points(r)
 if not a:continue
 x=sum(p[0]for p in a)/len(a);y0=sum(p[1]for p in a)/len(a);locs.append((r,x,y0));ax.scatter(x,y0,c=col(r['max_grade']),s=20)
mid=sum(x for r,x,y in locs)/len(locs);xmin=min(x for r,x,y in locs);xmax=max(x for r,x,y in locs);ymin=min(y for r,x,y in locs)-500;ymax=max(y for r,x,y in locs)+500
for side in [-1,1]:
 group=sorted([(r,x,y)for r,x,y in locs if(x<mid if side<0 else x>=mid)],key=lambda p:p[2]);step=(ymax-ymin)/max(1,len(group)-1)
 for i,(r,x,y0)in enumerate(group):
  yy=ymin+i*step;xx=xmin-4500 if side<0 else xmax+4500;ax.annotate(r['id'],(x,y0),xytext=(xx,yy),fontsize=8,fontweight='bold',ha='right'if side<0 else'left',color=col(r['max_grade']),arrowprops=dict(arrowstyle='-',lw=.45,color='#89968a'))
ax.set_xlim(xmin-6500,xmax+6500);ax.set_ylim(ymin-1000,ymax+1000)
ax.set_aspect('equal');ax.set_xlabel('BNG easting / metres',fontsize=8);ax.set_ylabel('BNG northing / metres',fontsize=8);ax.tick_params(labelsize=7);fig.tight_layout();fimg=TMP/'overview.png';fig.savefig(fimg,dpi=160);plt.close(fig);c.drawImage(str(fimg),32,180,width=W-64,height=360,preserveAspectRatio=True,anchor='c');p(c,'Locator diagram only:labels identify circuit areas, not exact starts or connecting lines. Use the website for detailed discovery and source confidence.',32,153,W-64,10);c.showPage()
principal=[r for r in R if r['principal']]
for k in range(2):
 base(c,'Clickable circuit inventory',2+k);y=p(c,'Mountain days / '+str(k+1),32,H-50,W-64,22,True)
 for r in principal[k*15:(k+1)*15]:
  status=r.get('decision','retained');target='../'+r.get('review_pdf',r['pdf']);title=E(r['title'].replace('Scramble – ',''));y=p(c,'<link href="'+E(target)+'"><b>'+r['id']+' / '+title+'</b></link><br/>'+E(r['region'])+' | '+E(r['range_km'])+'km | '+E(r['range_ascent'])+'m | '+E(r['hours'])+'h | '+E(status),32,y,W-64,8.2)
 if y<35:raise RuntimeError('Overview inventory overflow')
 c.showPage()
base(c,'Read the evidence / next review',4);y=p(c,'Using this review',32,H-50,W-64,25,True)
for title,text in [('What is ready to inspect','All original deliverables remain available.14 new proposals are independently described;6 have single-file role-labelled draft GPXs. A public Helvellyn activity is linked as an objective match with detours, not exact equivalence or copied geometry.'),('What is still incomplete','The Blencathra Sharp access/locator connection requires further guide review. Seven map-only proposals retain missing boundaries/approaches. Most priority dossiers are source-fact scaffolds, not full route narratives. Exact rock type, cliff aspect, escapes and current access are unknown unless specifically sourced.'),('Map and metrics','Dashed lines connect evidence locations only. A B waypoint can be a later landmark. Whole-day metrics are planning ranges. Supported-section distance/elevation profiles exclude unknown terrain; chord length is neither scramble length nor a valid ascent estimate.'),('Weather and personal lists','Optional gridded forecast comparisons and live mountain-weather links provide context, not route suitability. Favourites/todo/completed/comparison remain in the local browser; export your list for backup. No paid features or personal Komoot changes.'),('Release state','This is a review branch. New IDs and downloads are not published to the live website. Relative website/GPX/PDF links are intended for the complete review folder served over local HTTP. Existing public source and Komoot links open online.'),('Further work','Resolve highest-value remaining route evidence and exact boundaries, deepen the125 dossiers, extend crag/boulder coverage, investigate licensed geology polygons, and complete slow-network/failure testing before production release.')]:y=p(c,'<b>'+title+'</b><br/>'+E(text),32,y,W-64,10)
p(c,'<link href="../index.html">Review website</link> | <link href="../docs/REVIEW_GUIDE.md">Review guide / limitations</link> | <link href="https://solamadeus.github.io/lake-district-scrambling/">Existing v1 website</link>',32,y,W-64,10);c.save()
# Regional bundles combine existing two-page field sheets and new two-page review sheets.
regions=collections.defaultdict(list)
for r in principal:regions[r['region']].append(r)
regional=[];(V/'downloads/regions').mkdir(exist_ok=True)
for reg,rs in regions.items():
 out=fitz.open()
 for r in rs:
  d=fitz.open(V/r.get('review_pdf',r['pdf']));out.insert_pdf(d);d.close()
 # Preserve URI actions when PyMuPDF merges relative HTML/GPX links.
 for pg in out:
  for link in pg.get_links():
   if link.get('file'):
    from urllib.parse import unquote
    target=unquote(link['file']);out.xref_set_key(link['xref'],'A','<< /S /URI /URI '+fitz.get_pdf_str(target)+' >>')
 name=re.sub('[^A-Za-z0-9]+','_',reg).strip('_')+'_Review_Atlas.pdf';out.save(V/'downloads/regions'/name,garbage=4,deflate=True);regional.append({'region':reg,'path':'downloads/regions/'+name,'circuit_ids':[r['id']for r in rs],'pages':len(out)});out.close()
(V/'data/regional_atlases.json').write_text(json.dumps(regional,indent=2));(V/'research/pdf_layout_checks.json').write_text(json.dumps(measure,indent=2));(V/'data/circuits.json').write_text(json.dumps(R,ensure_ascii=False,separators=(',',':')));SC=json.loads((V/'data/scrambles.json').read_text());(V/'data/atlas.js').write_text('window.ATLAS='+json.dumps({'routes':R,'scrambles':SC},ensure_ascii=False,separators=(',',':'))+';');print('14 new two-page sheets,8 regional bundles,4-page overview.',measure)
