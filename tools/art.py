"""Icons and code-drawn esports illustrations (inline SVG)."""

_I = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7"/>',
    'swipe': '<path d="M4 12h16M8 8l-4 4 4 4M16 8l4 4-4 4"/>',
    'prep': '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
    'focus': '<circle cx="12" cy="12" r="7"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/>',
    'pressure': '<path d="M4 16a8 8 0 1 1 16 0"/><path d="M12 16l4-5"/><path d="M4 20h16"/>',
    'comms': '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    'reset': '<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4h4"/>',
    'drive': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    'understand': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    'patterns': '<path d="M3 17l5-5 4 3 7-8"/><path d="M15 7h4v4"/>',
    'practice': '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
    'review': '<path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v5h-5"/><path d="M9 12l2 2 4-4"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    'chat': '<path d="M4 20l1.4-4.2A8 8 0 1 1 8.4 19z"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'insta': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
    'tiktok': '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 3 2.5 5 5.5 5.3"/>',
    'linkedin': '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    'ext': '<path d="M7 17L17 7M9 7h8v8"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
    'users': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c2.8 0 5 2.2 5 5"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    'book': '<path d="M5 4h10a4 4 0 0 1 4 4v12H9a4 4 0 0 1-4-4z"/><path d="M9 8h6M9 12h6"/>',
    'moon': '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
}


def sicon(name):
    return icon(name).replace('<svg ', '<svg width="24" height="24" ', 1)


def icon(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_I[name]}</svg>')


MARK = ('<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><g class="mk-ring" stroke="#2BD4E3" '
        'stroke-width="2.6" stroke-linecap="round"><path d="M59.57 36.86A28 28 0 0 1 36.86 59.57"/>'
        '<path d="M27.14 59.57A28 28 0 0 1 4.43 36.86"/><path d="M4.43 27.14A28 28 0 0 1 27.14 4.43"/>'
        '<path d="M36.86 4.43A28 28 0 0 1 59.57 27.14"/><path d="M32 1v7M32 56v7M1 32h7M56 32h7"/></g>'
        '<path d="M22 44V20l20 24V20" stroke="#EAF5F8" stroke-width="4.2" stroke-linecap="square"/>'
        '<circle cx="32" cy="32" r="3.6" fill="#C3F160"/></svg>')

CY, LI, INK, LN = '#2BD4E3', '#C3F160', '#EAF5F8', 'rgba(226,240,246,.22)'

# ---- audience illustrations (400x250) ----
PLAYERS = f'''<svg viewBox="0 0 400 250" fill="none" aria-hidden="true">
<defs><clipPath id="scr"><rect x="104" y="34" width="192" height="116" rx="6"/></clipPath>
<linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity=".18"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></linearGradient></defs>
<rect x="96" y="26" width="208" height="132" rx="12" stroke="{CY}" stroke-width="2"/>
<rect x="104" y="34" width="192" height="116" rx="6" fill="#0A1322"/>
<g clip-path="url(#scr)">
<path d="M104 120h192M104 92h192M104 64h192M152 34v116M200 34v116M248 34v116" stroke="{LN}" stroke-width=".6"/>
<path class="draw" style="--len:260" d="M110 130l22-6 18 10 20-30 16 14 22-40 18 22 22-12 20-8 22 4" stroke="{LI}" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M110 130l22-6 18 10 20-30 16 14 22-40 18 22 22-12 20-8 22 4V150H110z" fill="url(#gl)"/>
<g class="scan"><rect x="104" y="40" width="192" height="2" fill="{CY}" opacity=".5"/></g>
<g stroke="{CY}" stroke-width="1.6"><circle cx="200" cy="74" r="14"/><path d="M200 54v8M200 86v8M180 74h8M212 74h8"/></g>
<circle class="pulse" cx="200" cy="74" r="2.5" fill="{LI}"/>
</g>
<path d="M190 158v18M170 180h60" stroke="{CY}" stroke-width="2" stroke-linecap="round"/>
<rect x="110" y="196" width="180" height="34" rx="8" stroke="{LN}" stroke-width="1.6"/>
<path d="M122 206h156M122 214h156M122 222h100" stroke="{LN}" stroke-dasharray="8 5" stroke-width="3"/>
<rect x="306" y="198" width="22" height="34" rx="11" stroke="{CY}" stroke-width="1.6"/><path d="M317 204v8" stroke="{CY}" stroke-width="1.6"/>
<g class="bob"><path d="M40 120v-14a32 32 0 0 1 64 0v14" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<rect x="32" y="112" width="18" height="34" rx="8" fill="#0E1727" stroke="{CY}" stroke-width="2"/><rect x="94" y="112" width="18" height="34" rx="8" fill="#0E1727" stroke="{CY}" stroke-width="2"/>
<path d="M41 146c0 16 12 22 28 22" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><circle cx="72" cy="168" r="4" fill="{LI}"/></g>
</svg>'''

TEAMS_NODES = [(200, 52), (318, 110), (276, 214), (124, 214), (82, 110)]


def _teams():
    lines, nodes = [], []
    pts = TEAMS_NODES
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % 5]
        lines.append(f'<path d="M{x} {y}L{x2} {y2}" stroke="{LN}" stroke-width="1.5"/>')
        lines.append(f'<path class="flow" d="M{x} {y}L200 134" stroke="{CY}" stroke-width="1.8" style="animation-delay:{i*0.3}s"/>')
        nodes.append(f'<g><circle cx="{x}" cy="{y}" r="20" fill="#0E1727" stroke="{CY}" stroke-width="2"/>'
                     f'<path d="M{x-8} {y+2}v-2a8 8 0 0 1 16 0v2" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
                     f'<rect x="{x-10}" y="{y+1}" width="5" height="7" rx="2" fill="{INK}"/><rect x="{x+5}" y="{y+1}" width="5" height="7" rx="2" fill="{INK}"/></g>')
    return (f'<svg viewBox="0 0 400 250" fill="none" aria-hidden="true">{"".join(lines)}'
            f'<circle class="spin" cx="200" cy="134" r="34" stroke="{LI}" stroke-width="1.5" stroke-dasharray="6 8"/>'
            f'<circle cx="200" cy="134" r="20" fill="#0E1727" stroke="{LI}" stroke-width="2.4"/>'
            f'<circle class="pulse" cx="200" cy="134" r="5" fill="{LI}"/>{"".join(nodes)}</svg>')


TEAMS = _teams()

ACADEMIES = f'''<svg viewBox="0 0 400 250" fill="none" aria-hidden="true">
<g stroke="{LN}" stroke-width=".6">{''.join(f'<path d="M0 {y}H400"/>' for y in range(20, 250, 30))}{''.join(f'<path d="M{x} 0V250"/>' for x in range(20, 400, 30))}</g>
<g stroke="{LN}" stroke-width="1.5">
<path d="M40 214h72v-34h72v-34h72v-34h72"/></g>
<path class="draw" style="--len:420" d="M60 206L136 170L212 136L288 100L352 62" stroke="{CY}" stroke-width="2.4" stroke-linecap="round"/>
<g fill="#0E1727" stroke="{CY}" stroke-width="2"><circle cx="60" cy="206" r="10"/><circle cx="136" cy="170" r="11"/><circle cx="212" cy="136" r="12"/><circle cx="288" cy="100" r="13"/></g>
<circle cx="352" cy="62" r="16" fill="#0E1727" stroke="{LI}" stroke-width="2.6"/><circle class="pulse" cx="352" cy="62" r="5" fill="{LI}"/>
<circle class="spin" cx="352" cy="62" r="26" stroke="{LI}" stroke-width="1.2" stroke-dasharray="4 7"/>
<g fill="{INK}"><circle cx="60" cy="206" r="3"/><circle cx="136" cy="170" r="3"/><circle cx="212" cy="136" r="3"/><circle cx="288" cy="100" r="3"/></g>
</svg>'''

# ---- page hero art (400x400) ----
ORBITS = f'''<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">
<circle cx="200" cy="200" r="178" stroke="{LN}"/>
<circle cx="200" cy="200" r="130" stroke="{LN}"/>
<circle cx="200" cy="200" r="82" stroke="{LN}"/>
<g class="spin"><circle cx="200" cy="200" r="178" stroke="{CY}" stroke-width="2" stroke-dasharray="60 1058"/><circle cx="378" cy="200" r="13" fill="#0E1727" stroke="{CY}" stroke-width="2"/><circle cx="378" cy="200" r="4" fill="{CY}"/></g>
<g class="spin r"><circle cx="200" cy="200" r="130" stroke="{LI}" stroke-width="2" stroke-dasharray="50 767"/><circle cx="200" cy="70" r="11" fill="#0E1727" stroke="{LI}" stroke-width="2"/><circle cx="200" cy="70" r="3.5" fill="{LI}"/></g>
<g class="spin" style="animation-duration:16s"><circle cx="118" cy="200" r="9" fill="#0E1727" stroke="{INK}" stroke-width="2"/></g>
<g stroke="{CY}" stroke-width="2.4" stroke-linecap="round"><circle cx="200" cy="200" r="36"/><path d="M200 150v18M200 232v18M150 200h18M232 200h18"/></g>
<circle class="pulse" cx="200" cy="200" r="6" fill="{LI}"/>
</svg>'''


def _loop():
    import math
    nodes = []
    names = ['understand', 'patterns', 'practice', 'review']
    for i, n in enumerate(names):
        a = -math.pi / 2 + i * math.pi / 2
        x, y = 200 + 140 * math.cos(a), 200 + 140 * math.sin(a)
        col = LI if i == 3 else CY
        nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="#0E1727" stroke="{col}" stroke-width="2.4"/>'
                     f'<g transform="translate({x-14:.1f} {y-14:.1f}) scale(1.17)" color="{col}">{sicon(n)}</g>')
    return (f'<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">'
            f'<circle cx="200" cy="200" r="140" stroke="{LN}" stroke-width="2"/>'
            f'<g class="spin" style="animation-duration:12s"><circle cx="200" cy="200" r="140" stroke="{CY}" stroke-width="3" stroke-linecap="round" stroke-dasharray="120 760"/></g>'
            f'<circle class="spin r" cx="200" cy="200" r="78" stroke="{LN}" stroke-dasharray="3 9"/>'
            f'<g transform="translate(176 176) scale(.75)">{MARK.replace("<svg ", "<svg width=64 height=64 ")}</g>'
            f'{"".join(nodes)}</svg>')


LOOP = _loop()


def _scope():
    import math
    noisy = []
    for i in range(0, 121):
        x = 70 + i * 2.2
        k = max(0.0, 1 - i / 70)
        y = 200 + k * (math.sin(i * 0.9) * 34 + math.sin(i * 2.3) * 18 + math.cos(i * 0.37) * 22)
        noisy.append(f'{x:.1f} {y:.1f}')
    d = 'M' + 'L'.join(noisy)
    pts = [tuple(map(float, q.split())) for q in noisy]
    plen = int(sum(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))) + 10
    return (f'<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">'
            f'<defs><clipPath id="sc"><circle cx="200" cy="200" r="150"/></clipPath></defs>'
            f'<circle cx="200" cy="200" r="172" stroke="{LN}"/><circle class="spin" cx="200" cy="200" r="172" stroke="{CY}" stroke-width="2" stroke-dasharray="2 12"/>'
            f'<circle cx="200" cy="200" r="150" fill="#0A1322" stroke="{CY}" stroke-width="2"/>'
            f'<g clip-path="url(#sc)" stroke="{LN}" stroke-width=".7">{"".join(f"<path d=\"M40 {y}H360\"/>" for y in range(80, 330, 30))}{"".join(f"<path d=\"M{x} 40V360\"/>" for x in range(80, 330, 30))}</g>'
            f'<g clip-path="url(#sc)"><path class="draw" style="--len:{plen};animation-duration:3.2s" d="{d}" stroke="{LI}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<g class="scan"><rect x="50" y="110" width="300" height="2" fill="{CY}" opacity=".45"/></g></g>'
            f'<circle class="pulse" cx="334" cy="200" r="5" fill="{LI}"/></svg>')


SCOPE = _scope()

EMBLEM = f'''<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">
<circle class="spin" cx="200" cy="200" r="186" stroke="{CY}" stroke-width="1.5" stroke-dasharray="2 10"/>
<circle class="spin r" cx="200" cy="200" r="160" stroke="{LN}" stroke-width="1.5" stroke-dasharray="40 20"/>
<g transform="translate(72 72) scale(4)">{MARK.replace('<svg ', '<svg width=64 height=64 ')}</g>
</svg>'''

SIGNAL = f'''<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">
<g stroke="{CY}" stroke-width="2"><circle class="pulse" cx="200" cy="200" r="60" opacity=".6"/></g>
<circle cx="200" cy="200" r="110" stroke="{LN}"/><circle cx="200" cy="200" r="160" stroke="{LN}"/>
<path class="flow" d="M200 200L330 90" stroke="{CY}" stroke-width="2"/><path class="flow" d="M200 200L70 120" stroke="{CY}" stroke-width="2" style="animation-delay:.4s"/>
<path class="flow" d="M200 200L300 330" stroke="{LI}" stroke-width="2" style="animation-delay:.8s"/><path class="flow" d="M200 200L90 300" stroke="{CY}" stroke-width="2" style="animation-delay:1.2s"/>
<g fill="#0E1727" stroke="{CY}" stroke-width="2"><circle cx="330" cy="90" r="18"/><circle cx="70" cy="120" r="18"/><circle cx="90" cy="300" r="18"/></g>
<circle cx="300" cy="330" r="18" fill="#0E1727" stroke="{LI}" stroke-width="2"/>
<g transform="translate(320 80) scale(.85)" color="{CY}">{sicon('chat')}</g>
<g transform="translate(60 110) scale(.85)" color="{CY}">{sicon('mail')}</g>
<g transform="translate(80 290) scale(.85)" color="{CY}">{sicon('insta')}</g>
<g transform="translate(290 320) scale(.85)" color="{LI}">{sicon('linkedin')}</g>
<circle cx="200" cy="200" r="34" fill="#0E1727" stroke="{LI}" stroke-width="2.4"/><circle cx="200" cy="200" r="6" fill="{LI}"/>
</svg>'''

QUESTION = f'''<svg viewBox="0 0 400 400" fill="none" aria-hidden="true">
<circle class="spin" cx="200" cy="200" r="170" stroke="{CY}" stroke-width="1.5" stroke-dasharray="3 11"/>
<path d="M90 120h170a24 24 0 0 1 24 24v80a24 24 0 0 1-24 24h-96l-40 34v-34H90a24 24 0 0 1-24-24v-80a24 24 0 0 1 24-24z" fill="#0E1727" stroke="{CY}" stroke-width="2.4"/>
<path d="M150 170a26 26 0 1 1 36 24c-6 3-10 8-10 15v4" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><circle cx="176" cy="234" r="5" fill="{INK}"/>
<g class="bob"><path d="M230 210h90a20 20 0 0 1 20 20v50a20 20 0 0 1-20 20h-10v28l-32-28h-48a20 20 0 0 1-20-20v-50a20 20 0 0 1 20-20z" fill="#0E1727" stroke="{LI}" stroke-width="2.4"/>
<path d="M246 255l14 14 26-28" stroke="{LI}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''

AUD_ART = {'players': PLAYERS, 'teams': TEAMS, 'academies': ACADEMIES}
PAGE_ART = {'programs': ORBITS, 'method': LOOP, 'science': SCOPE, 'academy': EMBLEM, 'faq': QUESTION, 'contact': SIGNAL}
