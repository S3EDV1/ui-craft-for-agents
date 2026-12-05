#!/usr/bin/env python3
"""Builds assets/banner-dark.svg and assets/banner-light.svg.
Usage: python3 scripts/make_banner.py PATH/TO/inter-latin-800-normal.woff   (Inter ExtraBold, SIL Open Font License; not stored in this repo)
Only the project name is converted to outlines (so it renders without the font); all other text uses the system font stack.
Needs fontTools (pip install fonttools). Run from the repo root."""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT = TTFont(sys.argv[1])
GS, CMAP, UPM = FONT.getGlyphSet(), FONT.getBestCmap(), FONT['head'].unitsPerEm

def outline(text, x, y, size):
    """Return (svg path data, advance width) for text with its baseline at (x, y)."""
    s = size / UPM; pen = SVGPathPen(GS); cx = 0
    for ch in text:
        g = CMAP[ord(ch)]
        GS[g].draw(TransformPen(pen, (s, 0, 0, -s, x + cx * s, y)))
        cx += GS[g].width
    return pen.getCommands(), cx * s

SYS = "-apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
NAME = 'UI Craft for Agents'
DESC = 'UI Craft for Agents, an AI coding agent skill for intentional React and Tailwind interfaces, motion guidance, and Arabic RTL reviews.'
THEMES = {
 'dark': dict(bg1='#0E0B14', bg2='#17122A', glow='#7C5CFF', glow_op='.38', o='#FF8A3D', v='#7C5CFF', t='#2DD4BF',
              name='#F5F2FF', body='#B9B2CF', label='#FF8A3D', pill_fill='#FFFFFF', pill_op='.07', pill_stroke='#FFFFFF', pill_sop='.20', pill_text='#E9E5F5',
              card='#1C1632', card_stroke='#7C5CFF', card_sop='.55', card_title='#F5F2FF', ghost_op='.05', ghost_stroke_op='.16', ring_bg='#122630', ring_track='#2DD4BF', shadow='.45'),
 'light': dict(bg1='#FBF9F4', bg2='#F1ECE0', glow='#5B3FE0', glow_op='.16', o='#E8691A', v='#5B3FE0', t='#0FA594',
               name='#1B1530', body='#4B4563', label='#C4540F', pill_fill='#FFFFFF', pill_op='.85', pill_stroke='#1B1530', pill_sop='.16', pill_text='#2A2540',
               card='#FFFFFF', card_stroke='#5B3FE0', card_sop='.35', card_title='#1B1530', ghost_op='.07', ghost_stroke_op='.20', ring_bg='#EAF7F4', ring_track='#0FA594', shadow='.18'),
}

def build(k, c):
    p1, w1 = outline('UI Craft', 64, 146, 72)
    p2, w2 = outline('for Agents', 64, 220, 72)
    assert max(w1, w2) < 520, (w1, w2)
    pills = [('MIT · text & code', 164), ('16 Stitch skills', 156), ('32 motion libraries & APIs', 236)]
    px, pill_svg = 64, ''
    for txt, w in pills:
        pill_svg += (f'<rect x="{px}" y="312" width="{w}" height="36" rx="18" fill="{c["pill_fill"]}" fill-opacity="{c["pill_op"]}" stroke="{c["pill_stroke"]}" stroke-opacity="{c["pill_sop"]}"/>'
                     f'<text x="{px + w/2}" y="335" text-anchor="middle" font-family="{SYS}" font-size="14" font-weight="600" fill="{c["pill_text"]}">{txt.replace("&", "&amp;")}</text>')
        px += w + 10
    bars = [10, 18, 26, 16, 30, 22, 12, 24, 14]
    wave = ''.join(f'<rect x="{1030 + i*12}" y="{333 - h}" width="6" height="{h}" rx="3" fill="{c["t"]}" fill-opacity="{0.55 + 0.05*(i%4)}"/>' for i, h in enumerate(bars))
    ghost_blocks = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c["name"]}" fill-opacity=".10"/>' for x, y, w, h in
                           [(752, 112, 150, 70), (752, 196, 110, 14), (752, 220, 150, 14), (752, 244, 130, 14), (752, 290, 90, 26)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-label="{DESC}">
<title>{DESC}</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c['glow']}" stop-opacity="{c['glow_op']}"/><stop offset="1" stop-color="{c['glow']}" stop-opacity="0"/></radialGradient>
<linearGradient id="art" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['o']}"/><stop offset="1" stop-color="{c['v']}"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity="{c['shadow']}"/></filter>
</defs>
<rect width="1200" height="400" fill="url(#bg)"/>
<ellipse cx="930" cy="190" rx="420" ry="300" fill="url(#glow)"/>
<text x="64" y="66" font-family="{SYS}" font-size="13" font-weight="700" letter-spacing="1.6" fill="{c['label']}">AGENT SKILL · REACT + TAILWIND · ARABIC RTL</text>
<g aria-hidden="true" fill="{c['name']}"><path d="{p1}"/><path d="{p2}"/></g>
<text font-family="{SYS}" font-size="21" font-weight="500" fill="{c['body']}"><tspan x="64" y="262">Guides AI coding agents</tspan><tspan x="64" y="290">to build more intentional UIs.</tspan></text>
{pill_svg}
<g transform="rotate(-9 827 205)"><rect x="732" y="80" width="190" height="250" rx="22" fill="{c['name']}" fill-opacity="{c['ghost_op']}" stroke="{c['name']}" stroke-opacity="{c['ghost_stroke_op']}"/>{ghost_blocks}</g>
<g filter="url(#sh)"><rect x="845" y="46" width="180" height="278" rx="28" fill="{c['card']}" stroke="{c['card_stroke']}" stroke-opacity="{c['card_sop']}"/></g>
<rect x="861" y="62" width="148" height="132" rx="18" fill="url(#art)"/>
<text x="861" y="230" font-family="{SYS}" font-size="22" font-weight="700" fill="{c['card_title']}">Today</text>
<rect x="861" y="266" width="148" height="40" rx="20" fill="{c['v']}"/>
<text x="935" y="291" text-anchor="middle" font-family="{SYS}" font-size="14" font-weight="700" fill="#FFFFFF">New project</text>
<g transform="rotate(8 1080 275)"><g filter="url(#sh)"><rect x="1010" y="188" width="140" height="174" rx="24" fill="{c['ring_bg']}" stroke="{c['t']}" stroke-opacity=".5"/></g>
<circle cx="1080" cy="248" r="32" fill="none" stroke="{c['ring_track']}" stroke-opacity=".22" stroke-width="9"/>
<circle cx="1080" cy="248" r="32" fill="none" stroke="{c['ring_track']}" stroke-width="9" stroke-linecap="round" stroke-dasharray="144.8 201.1" transform="rotate(-90 1080 248)"/>
<text x="1080" y="254" text-anchor="middle" font-family="{SYS}" font-size="16" font-weight="700" fill="{c['card_title']}">72%</text>
{wave}</g>
</svg>
'''
for k, c in THEMES.items():
    open(f'assets/banner-{k}.svg', 'w', encoding='utf-8').write(build(k, c))
print('wrote assets/banner-dark.svg and assets/banner-light.svg')
