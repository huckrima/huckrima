"""Rebuild the self-contained SVG artwork for the GitHub profile. No dependencies."""
from pathlib import Path
from math import cos, sin, pi
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
INK, CYAN, GOLD, PAPER = '#071416', '#5de2d4', '#d2ab6f', '#eee9db'

def point(r, degrees):
    a = degrees * pi / 180
    return f'{r*cos(a):.2f},{r*sin(a):.2f}'

def poly(r, n, start=-90, step=1):
    return ' '.join(point(r, start + i*360/n*step) for i in range(n))

def svg(width, height, title, body, css=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">Eigenständige geometrische Illustration für Markus' GitHub-Profil.</desc>
<defs><pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#18403f" stroke-width=".5" opacity=".55"/></pattern>
<radialGradient id="halo"><stop stop-color="#1b6960" stop-opacity=".32"/><stop offset="1" stop-color="#071416" stop-opacity="0"/></radialGradient></defs>
<style>text{{fill:{PAPER}}}.mono{{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}}.fine{{fill:none;stroke:{CYAN};stroke-width:1}}{css}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="100%" height="100%" rx="8" fill="{INK}"/>
<rect width="100%" height="100%" rx="8" fill="url(#grid)"/>
{body}</svg>'''

ticks = ''.join(f'<path d="M{point(227 if i%5==0 else 233,i*3)} L{point(243,i*3)}" stroke="{GOLD if i%5==0 else CYAN}" opacity="{.8 if i%5==0 else .35}"/>' for i in range(120))
rays = ''.join(f'<path d="M{point(37,i*7.5)} L{point(48 if i%2 else 55,i*7.5)}"/>' for i in range(48))
symbols = [
    '<path d="M-12 0a12 12 0 1 0 16-16A15 15 0 1 1-12 0Z"/>',
    '<circle r="10"/><path d="M-10-20Q0-8 10-20M0 10V25M-7 19H7"/>',
    '<path d="M-18 0C-18-18 0-18 0 0S18 18 18 0S0-18 0 0S-18 18-18 0Z"/>',
    '<path d="M0-22V22M-15-9V0Q-15 15 0 15Q15 15 15 0V-9M-6 16L0 23L6 16"/>',
    '<path d="M-15-13H15L0 15ZM-13 3H13"/>',
    '<path d="M0-22V22M-13-14Q-13 8 0 8Q13 8 13-14M-6 22H6"/>'
]
medallions = ''
for i, icon in enumerate(symbols):
    x,y=point(209,-90+i*60).split(',')
    medallions += f'<g transform="translate({x} {y})"><circle r="26" fill="{INK}" stroke="{GOLD}" stroke-width=".9"/><g fill="none" stroke="{PAPER}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">{icon}</g></g>'

hero = f'''
<ellipse cx="841" cy="315" rx="380" ry="315" fill="url(#halo)"/>
<g fill="none" stroke="#326561" stroke-width=".8"><path d="M32 65H1168M32 559H1168"/><path d="M32 40V65H57M1143 65H1168V40M32 584V559H57M1143 559H1168V584" stroke="{CYAN}"/></g>
<g transform="translate(53 39)" fill="none" stroke="{PAPER}"><path d="M0-14L14 0L0 14L-14 0Z"/><circle r="9"/><path d="M0-19V19M-19 0H19" stroke="{CYAN}"/></g>
<text x="80" y="44" class="mono" font-size="12" letter-spacing="3">HUCKRIMA</text>
<text x="1147" y="44" text-anchor="end" class="mono" font-size="10" letter-spacing="2" opacity=".55">GITHUB / PERSONAL</text>
<text x="65" y="167" class="mono" font-size="12" letter-spacing="3" opacity=".6">@huckrima</text>
<path d="M65 190H112" stroke="{GOLD}" stroke-width="2"/>
<text x="55" y="300" font-family="Georgia,Times New Roman,serif" font-size="100" letter-spacing="4">MARKUS<tspan fill="{CYAN}">.</tspan></text>
<g transform="translate(68 347)" fill="none" stroke="{CYAN}" stroke-width="1" opacity=".6"><path d="M0 12L12 0L24 12L12 24ZM47 0L61 24H33ZM85 0V24M73 12H97"/><circle cx="128" cy="12" r="12"/><path d="M116 12H140M128 0V24"/><path d="M164 0L180 12L164 24L148 12Z"/><circle cx="164" cy="12" r="5"/></g>
<text x="65" y="466" class="mono" font-size="11" fill="{GOLD}" letter-spacing="3">4D 41 52 4B 55 53</text>
<path d="M65 490H440" stroke="#326561" stroke-width=".7"/>
<g transform="translate(841 312)" fill="none" stroke-width=".8">
 <circle r="263" stroke="{CYAN}" stroke-dasharray="1 6" opacity=".65"/>
 <g class="outer">{ticks}</g>
 <circle r="217" stroke="{GOLD}"/><circle r="202" stroke="{GOLD}" opacity=".65"/>
 <g class="inner" stroke="{CYAN}" opacity=".55"><ellipse rx="255" ry="102" transform="rotate(-28)"/><ellipse rx="255" ry="102" transform="rotate(28)"/><polygon points="{poly(185,3)}"/><polygon points="{poly(185,3,90)}"/><circle r="185" stroke-dasharray="3 8"/></g>
 <g stroke="{PAPER}" opacity=".75"><polygon points="{poly(160,6)}"/><path d="M0-185V185M-185 0H185" stroke="{CYAN}" opacity=".4"/></g>
 <g stroke="{GOLD}" opacity=".65">{rays}</g>
 <path d="M-78 0Q0-65 78 0Q0 65-78 0Z" stroke="{PAPER}" stroke-width="1.3"/>
 <circle r="24" stroke="{CYAN}"/><path d="M-34 0H34M0-34V34" stroke="{CYAN}"/>
 <circle r="7" fill="{CYAN}" stroke="none" class="pulse"/>
 <g class="orbit"><circle cx="263" r="4" fill="{CYAN}" stroke="none"/><circle cy="-185" r="3" fill="{GOLD}" stroke="none"/></g>
 {medallions}
</g>
<text x="53" y="593" class="mono" font-size="10" letter-spacing="2" opacity=".45">01001101 · 01001000</text>
<g transform="translate(1087 588)" stroke="{CYAN}" stroke-width="2" opacity=".6"><path d="M0-3V3M6-7V7M12-11V11M18-5V5M24-8V8M30-2V2"/></g>
'''
css='''@keyframes spin{to{transform:rotate(360deg)}}@keyframes counter{to{transform:rotate(-360deg)}}@keyframes pulse{50%{opacity:.35}}.outer{animation:spin 180s linear infinite}.inner{animation:counter 120s linear infinite}.orbit{animation:spin 28s linear infinite}.pulse{animation:pulse 5s ease-in-out infinite}'''
(ASSETS/'sigil.svg').write_text(svg(1200,620,'Markus · huckrima — animiertes geometrisches Siegel',hero,css))

icons = [
 ('repositories','REPOSITORIES','01', '<path d="M-13-14L-30 0L-13 14M13-14L30 0L13 14M6-25L-6 25"/>'),
 ('stars','STARS','02','<path d="M0-30L7-8L30 0L7 8L0 30L-7 8L-30 0L-7-8Z"/><circle r="40" stroke-dasharray="1 6"/><circle cx="30" cy="-28" r="3"/>'),
 ('activity','AKTIVITÄT','03','<path d="M-37 0H-23L-14-18L-3 23L9-30L19 9L25 0H37"/><circle r="42" stroke-dasharray="2 7"/>')
]
for name,label,num,icon in icons:
    body=f'''<rect x=".5" y=".5" width="379" height="175" rx="7" fill="none" stroke="#326561"/>
<g transform="translate(76 88)" stroke="{CYAN}" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
<path d="M139 42V134" stroke="#326561"/>
<text x="164" y="64" class="mono" font-size="10" letter-spacing="2" opacity=".5">/{num}</text>
<text x="164" y="99" class="mono" font-size="16" letter-spacing="1.2">{label}</text>
<path d="M164 119H194M326 119H345M339 113L345 119L339 125" fill="none" stroke="{GOLD}"/>
'''
    (ASSETS/f'{name}.svg').write_text(svg(380,176,label,body))

footer='''<path d="M25 35H465M735 35H1175" stroke="#326561"/>
<g transform="translate(600 35)" fill="none" stroke="#d2ab6f"><path d="M0-16L16 0L0 16L-16 0Z"/><circle r="8"/><path d="M-26 0H26M0-26V26" stroke="#5de2d4"/></g>
<text x="25" y="70" class="mono" font-size="11" letter-spacing="2" opacity=".55">&gt; ZNEXHF_</text>
<text x="1175" y="70" class="mono" font-size="10" text-anchor="end" letter-spacing="2" opacity=".55">ROT / 13</text>'''
(ASSETS/'cipher.svg').write_text(svg(1200,96,'Versteckte Nachricht: ZNEXHF — ROT13',footer))

readme='''<p align="center">
  <img src="./assets/sigil.svg" width="100%" alt="Markus · @huckrima — leuchtendes geometrisches Siegel mit langsam rotierenden Ringen und kreisendem Lichtpunkt" />
</p>

<p align="center">
  <a href="https://github.com/huckrima?tab=repositories"><img src="./assets/repositories.svg" width="32%" alt="Repositories öffnen" /></a>
  <a href="https://github.com/huckrima?tab=stars"><img src="./assets/stars.svg" width="32%" alt="GitHub Stars öffnen" /></a>
  <a href="https://github.com/huckrima?tab=overview#js-contribution-activity-description"><img src="./assets/activity.svg" width="32%" alt="GitHub-Aktivität öffnen" /></a>
</p>

<p align="center">
  <img src="./assets/cipher.svg" width="100%" alt="Versteckte Nachricht: ZNEXHF — ROT13" />
</p>

<details>
  <summary>⌘ / entschlüsseln</summary>

```text
ZNEXHF               → ROT13 → MARKUS
4D 41 52 4B 55 53     → HEX   → MARKUS
01001101 · 01001000   → ASCII → M · H
```

</details>
'''
(ROOT/'README.md').write_text(readme)
print('Created README.md and 5 self-contained SVG assets.')
