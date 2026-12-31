from pathlib import Path
import json,shutil,re
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';S=Path('work/v2_field_sheets.py').read_text();WEB='https://solamadeus.github.io/lake-district-scrambling/'
# A bounded renderer derived from the existing review renderer; existing92/34-page editions untouched.
S=S.replace("base(c,rid+' / map',1)","base(c,rid+' / map',1)").replace('V2 DEVELOPMENT REVIEW','SCRAMBLING FIELD ATLAS').replace("' / development review'","' / field sheet'")
S=S.replace("r['decision']+' / '+E(r['development_status'])","E(r['availability_label'])")
S=S.replace('Review website (relative/offline)','Interactive circuit / sources').replace('One draft GPX (relative/offline)','Download planning GPX').replace('Existing public Komoot example','Public route example (scope differs)')
S=S.replace('../../index.html#circuit=',WEB+'#circuit=').replace("'../../'+E(r['gpx'])",repr(WEB)+"+E(r['gpx'])")
S=S.replace('New circuit IDs and relative review links are not live on production until an approved release. Serve the review folder locally for website links. No personal Komoot uploads. Recheck BMC RAD/FRCC; summer grades do not describe winter conditions.','Planning connections are not climbing lines. Check the linked guidebook/topo, access and current conditions. Summer grades do not describe winter difficulty. Source-supported geometry is not field verification.')
S=S.replace('Development review - no merge or publication yet','A geographical guide to30 mountain-day plans')
S=S.replace('Lake District<br/>Scrambling discovery v2','Lake District<br/>Scrambling Atlas')
S=S.replace('Development review - no merge or publication yet','30 mountain-day plans /389 source records')
S=S.replace("# Scalable regional locator overview, no invented circuit geometry.","# Simplified geographical Lake District overview from existing licensed context.")
a=S.index('fig,ax=plt.subplots(figsize=(7,5))',S.index('# Simplified geographical'));b=S.index("c.showPage()\nprincipal=",a)
S=S[:a]+'''fig,ax=plt.subplots(figsize=(7,6));fig.patch.set_facecolor(paper);ax.set_facecolor(paper);bounds=(312000,494500,339000,530500);q=ctx.iloc[ctx.sindex.query(box(*bounds),predicate='intersects')];ct=cont.iloc[cont.sindex.query(box(*bounds),predicate='intersects')];ct=ct[ct.PROP_VALUE.astype(float)%100==0];ct.plot(ax=ax,color='#c2b49c',linewidth=.25,alpha=.6)
for kinds,color,fc in [(['water'],'#8bb7c3','#c8e3e7'),(['wood','forest'],'#bdc9ad','#e3e9d8')]:
 a=q[q.kind.isin(kinds)&q.geom_type.isin(['Polygon','MultiPolygon'])];a=a[a.geometry.area>30000]
 if len(a):a.plot(ax=ax,edgecolor=color,facecolor=fc,linewidth=.3)
a=q[q.kind.eq('road')&q.geom_type.isin(['LineString','MultiLineString'])];a.plot(ax=ax,color='#b3a68f',linewidth=.35,alpha=.65)
locs=[]
for r in R:
 if not r['principal']:continue
 a=points(r)
 if not a:continue
 for seg in r['segments']:
  pp=[B.transform(*p[:2])for p in seg['points']];ax.plot(*zip(*pp),c=col(r['max_grade']),lw=.8,alpha=.8,ls='-'if seg['attributes']['role']=='supported'else(0,(2,3)))
 x=sum(p[0]for p in a)/len(a);yy=sum(p[1]for p in a)/len(a);locs.append((r,x,yy));ax.scatter(x,yy,c=col(r['max_grade']),s=13,zorder=6)
# Short leader labels in the geographical map margins avoid overlapping circuit IDs.
mid=326000;ymin=496000;ymax=529000
for side in [-1,1]:
 group=sorted([(r,x,y)for r,x,y in locs if(x<mid if side<0 else x>=mid)],key=lambda p:p[2]);step=(ymax-ymin)/max(1,len(group)-1)
 for i,(r,x,yy)in enumerate(group):
  ly=ymin+i*step;lx=312700 if side<0 else338300;ax.annotate(r['id'],(x,yy),xytext=(lx,ly),fontsize=7.5,fontweight='bold',ha='left'if side<0 else'right',color=col(r['max_grade']),arrowprops=dict(arrowstyle='-',lw=.35,color='#88978a'),bbox=dict(fc=paper,ec='none',pad=.2),zorder=8)
for name in ['Keswick','Buttermere','Glenridding','Coniston','Wasdale Head','Eskdale Green','Ambleside','Elterwater','Grasmere']:
 a=q[(q.name==name)&q.geom_type.eq('Point')]
 if not a.empty:
  g=a.iloc[0].geometry;ax.scatter(g.x,g.y,c=ink,s=6);ax.text(g.x+150,g.y+150,name,fontsize=6.2,color=ink,bbox=dict(fc=paper,ec='none',alpha=.85,pad=.2),zorder=9)
for name in ['Derwent Water','Buttermere','Crummock Water','Wast Water','Thirlmere','Ullswater','Windermere','Coniston Water']:
 a=q[(q.name==name)&q.kind.eq('water')&q.geom_type.isin(['Polygon','MultiPolygon'])]
 if not a.empty:
  g=a.loc[a.geometry.area.idxmax()].geometry.representative_point();ax.text(g.x,g.y,name,fontsize=6,color='#426d7b',ha='center',rotation=65 if name in ['Thirlmere','Coniston Water']else0,bbox=dict(fc='#e0f0f3',ec='none',alpha=.75,pad=.2),zorder=7)
ax.plot([313500,318500],[495500,495500],c=ink,lw=2);ax.text(313500,496000,'5km',fontsize=7);ax.annotate('N',(337000,529500),xytext=(337000,527000),arrowprops=dict(arrowstyle='->',color=ink),ha='center',fontsize=8);ax.set_xlim(bounds[0],bounds[2]);ax.set_ylim(bounds[1],bounds[3]);ax.set_aspect('equal');ax.set_axis_off();fig.tight_layout(pad=.2);fimg=TMP/'geographical_overview.png';fig.savefig(fimg,dpi=180);plt.close(fig);c.drawImage(str(fimg),32,143,width=W-64,height=430,preserveAspectRatio=True,anchor='c');p(c,'Geographical overview:IDs link to the circuit inventory. Lakes, woodland, roads and100m contours provide context. Coloured route lines retain indicative gaps; source-location plans are shown as points. Contains OS data (OGLv3) and OpenStreetMap contributors (ODbL).',32,127,W-64,9);c.showPage()
''' +S[b+len('c.showPage()\n'):]
S=S.replace("target='../'+r.get('review_pdf',r['pdf'])","target="+repr(WEB)+"+r.get('review_pdf',r['pdf'])")
S=S.replace('Using this review','Using the atlas').replace('Read the evidence / next review','Read the evidence / route availability').replace('What is ready to inspect','Route availability').replace('What is still incomplete','Evidence limitations').replace('Release state','Website and downloads').replace('This is a review branch. New IDs and downloads are not published to the live website. Relative website/GPX/PDF links are intended for the complete review folder served over local HTTP. Existing public source and Komoot links open online.','Use the published interactive atlas for current notes and source links. Download GPXs and field sheets before leaving signal coverage. Referenced public route examples can differ from the intended itinerary.').replace("status=r.get('decision','retained')","status=r['availability_label']")
S=S.replace('../index.html',WEB).replace('../docs/REVIEW_GUIDE.md',WEB+'docs/REVIEW_GUIDE.md').replace('Review website','Interactive atlas').replace('Review guide / limitations','Evidence guide / limitations').replace('Existing v1 website','Website')
S=S.replace('if side<0 else338300','if side<0 else 338300').replace(']else0',']else 0')
Path('work/p1_render_fields.py').write_text(S)
print('Prepared bounded field-sheet/overview publisher renderer.')
