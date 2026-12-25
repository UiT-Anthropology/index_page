"""Homepage map content; geographic anchors are representative research areas, not animal ranges."""
from pathlib import Path
from html import escape
import math
import json

# lon, lat, button x/y. Leader lines preserve geography when buttons are separated.
SITES = {
    'reindeer': (25.51,69.47,58,19),
    'king-crabs': (29.7,70.2,78,30),
    'seals': (24.52,65.68,74,73),
    'lapland-cattle': (25.7,67.5,54,58),
    'polar-bears': (-21.97,70.49,34,27),
    'muskoxen': (-50.69,67.01,20,57),
}
PHOTO_FRAMING = {
    'reindeer': ('50% 62%', 1.05),
    'king-crabs': ('50% 75%', 1.65),
    'seals': ('58% 48%', 1.25),
    'lapland-cattle': ('68% 28%', 1.15),
    'polar-bears': ('78% 53%', 1.2),
    'muskoxen': ('74% 56%', 1.35),
}
def project(lon, lat):
    r=(90-lat)*9.15; a=math.radians(lon)
    # Match the research-sector magnification in generate-map.mjs.
    return 500+(500+r*math.sin(a)-450)*2.15, 500+(500-r*math.cos(a)-360)*2.15

def build_map(cases):
    base=Path('dist/assets/arctic-polar-map.svg').read_text(encoding='utf-8')
    photos=json.loads(Path('dist/assets/map-photos/sources.json').read_text(encoding='utf-8'))
    callouts=[]; pins=[]; legend=[]
    for i,c in enumerate(cases,1):
        key=c['id']; lon,lat,px,py=SITES[key]
        x,y=project(lon,lat)
        callouts.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{px*10}" y2="{py*10}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
        # Muskox modelling also draws on a second, distinct site in NE Greenland.
        if key=='muskoxen':
            zx,zy=project(-20.57,74.47)
            callouts.append(f'<line x1="{zx:.1f}" y1="{zy:.1f}" x2="{px*10}" y2="{py*10}"/><circle cx="{zx:.1f}" cy="{zy:.1f}" r="4"/>')
        photo=photos[key]; position,scale=PHOTO_FRAMING[key]
        icon=f'<span class="species-photo" style="--photo-position:{position};--photo-scale:{scale}"><img src="./assets/map-photos/{escape(photo["file"])}" alt="" decoding="async" loading="lazy"/></span>'
        credit=f'<p class="map-photo-credit">Photo: <a href="{escape(photo["source"])}">{escape(photo["author"])}</a>'
        if photo['licenseUrl']:
            credit+=f' · <a href="{escape(photo["licenseUrl"])}">{escape(photo["license"])}</a>'
        else:
            credit+=f' · {escape(photo["license"])}'
        credit+=' · cropped for display</p>'
        name=escape(c['name']); place=escape(c['place']); region=escape(c['region'])
        pins.append(f'<button class="animal-pin species-pin" type="button" data-pin="{key}" style="--pin-x:{px}%;--pin-y:{py}%" aria-label="Explore {name} · {region}" aria-controls="{key}-project" aria-expanded="false">{icon}<span class="species-pin-name">{name}</span></button><section class="pin-popup" id="{key}-project" role="dialog" aria-modal="false" aria-labelledby="{key}-map-title" hidden><button class="pin-popup-close" type="button" aria-label="Close {name}">×</button><span class="pin-popup-kicker">{region}</span><h3 id="{key}-map-title">{name}</h3><p class="map-place">{place}</p><p>{escape(c["summary"])}</p><a class="pin-link" href="./case-{key}.html">Explore the case →</a></section>')
        pins[-1]=pins[-1].replace('</section>',credit+'</section>')
        legend.append(f'<button type="button" data-map-target="{key}"><span>{i:02}</span>{name}</button>')
    body=base+'<svg class="map-callouts" viewBox="0 0 1000 1000" aria-hidden="true">'+''.join(callouts)+'</svg>'+''.join(pins)+'<span class="map-country-label" role="status" aria-live="polite"></span>'
    legend='<div class="map-legend"><p class="map-instruction">Six species. One shared Arctic.<br/>Hover over a country. Select a species.</p><nav class="map-species-list" aria-label="Explore all six species">'+''.join(legend)+'</nav><p class="map-source">Research locations, not species ranges.<br/>North-polar projection · <a href="https://www.naturalearthdata.com/downloads/50m-cultural-vectors/">Natural Earth</a></p></div><!-- /map-legend -->'
    return body,legend
