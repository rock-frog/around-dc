import shapefile, json, sys
from shapely.geometry import shape, box, mapping, LineString, MultiLineString, Polygon, MultiPolygon
from shapely.ops import unary_union, linemerge
X='/home/user/ne/x/'
BB=box(-77.95,37.95,-76.15,39.6)
def recs(n,f=None):
    r=shapefile.Reader(X+f'{n}/{f or n}.shp')
    for sr in r.iterShapeRecords():
        if sr.shape.shapeType==0: continue
        g=shape(sr.shape.__geo_interface__)
        if not g.is_valid: g=g.buffer(0)
        if g.intersects(BB): yield g.intersection(BB), sr.record.as_dict()
def q(c): return [round(c[0],4),round(c[1],4)]
def lines(g):
    if g.is_empty: return []
    if isinstance(g,LineString): return [g]
    if hasattr(g,'geoms'): return [x for gg in g.geoms for x in lines(gg)]
    return []
def polys(g):
    if g.is_empty: return []
    if isinstance(g,Polygon): return [g]
    if hasattr(g,'geoms'): return [x for gg in g.geoms for x in polys(gg)]
    return []
def ring(r,tol):
    c=list(r.simplify(tol).coords) if tol else list(r.coords)
    out=[];prev=None
    for p in c:
        qq=q(p)
        if qq!=prev: out.append(qq); prev=qq
    return out
def pj(p,tol):
    p=p.simplify(tol,preserve_topology=True)
    if p.area<1e-6: return None
    return [ring(p.exterior,0)]+[ring(i,0) for i in p.interiors if Polygon(i).area>1e-6]
land=unary_union([g for g,d in recs('ne_10m_land')])
water=BB.difference(land)
for g,d in recs('ne_10m_lakes'): water=water.union(g)
W=[x for p in polys(water) if (x:=pj(p,0.0008))]
U=[x for g,d in recs('ne_10m_urban_areas') for p in polys(g) if (x:=pj(p,0.002))]
R={'m':[],'p':[],'s':[],'o':[]};SH=[]
for g,d in recs('ne_10m_roads_north_america'):
    t=d['type'];c=d['class']
    k='m' if t in('Freeway','Tollway') else 'p' if t=='Primary' else 's' if t=='Secondary' else 'o'
    for l in lines(g):
        cc=ring(l,0.0006)
        if len(cc)>=2: R[k].append(cc)
    num=str(d['number']).strip()
    if num and c in('Interstate','Federal') and lines(g):
        L=max(lines(g),key=lambda z:z.length)
        if L.length>0.05:
            SH.append({'t':'I' if c=='Interstate' else 'US','n':num,'at':[q(L.interpolate(f,normalized=True).coords[0]) for f in ([0.5] if L.length<0.4 else [0.25,0.75])]})
riv=[]
for g,d in recs('ne_10m_rivers_lake_centerlines'):
    for l in lines(g.difference(water.buffer(0.001))): riv.append(ring(l,0.0008))
for g,d in recs('ne_10m_rivers_north_america'):
    for l in lines(g.difference(water.buffer(0.001))): riv.append(ring(l,0.0008))
out={'src':'Natural Earth 1:10m','bbox':[-77.95,37.95,-76.15,39.6],'water':W,'urban':U,'roads':R,'rivers':riv,'shields':SH}
json.dump(out,open(sys.argv[1],'w'),separators=(',',':'))
print({k:len(v) for k,v in R.items()},len(W),len(U),len(SH),len(riv))
