from pathlib import Path
import json,math,csv
import geopandas as gpd
from shapely.geometry import LineString,box
from pyproj import Transformer
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';R=json.load((V/'research/new_circuit_proposals.json').open());B=Transformer.from_crs(4326,27700,always_xy=True);ctx=gpd.read_file(P/'Data/open_data/topographic_context.gpkg');cont=gpd.read_file(P/'Data/open_data/terrain50_contours.gpkg',layer='contours_10m');water=ctx[ctx.kind.eq('water')&ctx.geom_type.isin(['Polygon','MultiPolygon'])];reviews=[]
for r in R:
 if not r['segments']:continue
 a=[B.transform(*p[:2])for s in r['segments']for p in s['points']];xs,ys=zip(*a);b=(min(xs)-500,min(ys)-500,max(xs)+500,max(ys)+500);fig,ax=plt.subplots(figsize=(11,9));fig.patch.set_facecolor('#faf7ed');ax.set_facecolor('#faf7ed');q=ctx.iloc[ctx.sindex.query(box(*b),predicate='intersects')];ct=cont.iloc[cont.sindex.query(box(*b),predicate='intersects')];ct[ct.is_index].plot(ax=ax,color='#c4aa8e',linewidth=.4);q[q.kind.eq('water')&q.geom_type.isin(['Polygon','MultiPolygon'])].plot(ax=ax,color='#b5dce1');q[q.kind.eq('path')].plot(ax=ax,color='#c9c4b8',linewidth=.5)
 for i,s in enumerate(r['segments']):
  x=[B.transform(*p[:2])for p in s['points']];ln=LineString(x);ind=s['attributes']['role']!='supported';ax.plot(*zip(*x),color='#bc4c27'if ind else'#284e5a',lw=1.5,ls='--'if ind else'-');mid=ln.interpolate(.5,normalized=True);ax.text(mid.x,mid.y,str(i),fontsize=8,bbox=dict(fc='white',ec='none',alpha=.8))
  if ind:
   idx=water.sindex.query(ln,predicate='intersects');wet=sum(ln.intersection(g).length for g in water.iloc[idx].geometry)
   reviews.append({'route_id':r['id'],'segment':i,'name':s['attributes']['name'],'chord_m':round(ln.length),'water_polygon_intersection_m':round(wet),'review':'needs review'if wet>10 or ln.length>400 else'short source-supported planning connection; not physical line'})
 for l in r['logs']:
  for role,p in [('A',l['entry']),('B',l['onward'])]:x,y=B.transform(p[1],p[0]);ax.scatter(x,y,c='#b94230');ax.annotate(l['pair']+role,(x,y),xytext=(5,5),textcoords='offset points',fontsize=10)
 q=q[(q.geom_type=='Point')&q.kind.isin(['peak','village','hamlet'])&q.name.ne('')]
 for p in q.itertuples():ax.text(p.geometry.x,p.geometry.y,p.name,fontsize=7,color='#31564a')
 ax.set_xlim(b[0],b[2]);ax.set_ylim(b[1],b[3]);ax.set_aspect('equal');ax.set_title(r['title']);fig.tight_layout();fig.savefig(V/f'research/{r["id"]}_geometry_review.png',dpi=125);plt.close(fig)
with(V/'research/indicative_connection_review.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=reviews[0]);w.writeheader();w.writerows(reviews)
print(reviews)
