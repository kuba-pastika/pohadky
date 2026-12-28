# mapa.svg z dat Natural Earth (volné dílo). Použití: python make_map.py ne_50m_admin_0_countries.geojson
import json, sys, math
from PIL import Image, ImageDraw
L0, L1, B0, B1 = -11.0, 35.0, 35.0, 71.5
W = 600; k = W / ((L1 - L0) * math.cos(math.radians(52))); H = round((B1 - B0) * k)
NAMES = {'CZE':'Česko','AUT':'Rakousko','DEU':'Německo','POL':'Polsko','SVK':'Slovensko','DNK':'Dánsko','NOR':'Norsko','SWE':'Švédsko','FIN':'Finsko'}
def xy(lon, lat): return ((lon - L0) * math.cos(math.radians(52)) * k, (B1 - lat) * k)
out, png = [], Image.new('RGB', (W, H), '#cfe4ee'); dr = ImageDraw.Draw(png)
for f in json.load(open(sys.argv[1], encoding='utf-8'))['features']:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    code = f['properties']['ADM0_A3']; path = ''
    for poly in polys:
        ring = poly[0]
        if not any(L0 - 3 < x < L1 + 3 and B0 - 3 < y < B1 + 3 for x, y in ring): continue
        pts = []
        for x, y in ring:
            p = xy(x, y)
            if not pts or math.dist(p, pts[-1]) > 1.6: pts.append(p)
        if len(pts) < 4: continue
        path += 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z'
        dr.polygon(pts, fill='#f2b84b' if code in NAMES else '#efe6d2', outline='#6b5a45')
    if path:
        name = f' data-c="{NAMES[code]}"' if code in NAMES else ''
        out.append(f'<path{name} d="{path}"/>')
labels = {'Česko':(15.4,49.8),'Rakousko':(14.3,47.5),'Německo':(10.2,51.0),'Polsko':(19.3,52.2),'Slovensko':(19.6,48.7),'Dánsko':(9.3,55.9),'Norsko':(8.8,61.2),'Švédsko':(15.6,62.8),'Finsko':(26.0,63.3)}
for n,(a,b) in labels.items():
    x,y = xy(a,b); out.append(f'<text x="{x:.0f}" y="{y:.0f}" data-c="{n}">{n}</text>')
open('mapa.svg','w',encoding='utf-8').write(f'<svg id="map" viewBox="0 0 {W} {H}" role="img" aria-label="Mapa Evropy">' + ''.join(out) + '</svg>')
png.save(sys.argv[2])
