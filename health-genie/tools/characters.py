"""Health Genie characters (flat style) as standalone SVG drawing helpers."""
INK = '#23302A'

def star(cx, cy, s, c):
    return (f'<path d="M{cx} {cy-s}L{cx+s*0.3:.1f} {cy-s*0.3:.1f}L{cx+s} {cy}L{cx+s*0.3:.1f} {cy+s*0.3:.1f}'
            f'L{cx} {cy+s}L{cx-s*0.3:.1f} {cy+s*0.3:.1f}L{cx-s} {cy}L{cx-s*0.3:.1f} {cy-s*0.3:.1f}Z" fill="{c}"></path>')

def heart(cx, cy, s):
    return (f'<path d="M{cx} {cy+s*0.9:.1f}C{cx-s*1.2:.1f} {cy+s*0.1:.1f} {cx-s*1.1:.1f} {cy-s*0.9:.1f} {cx-s*0.5:.1f} {cy-s*0.9:.1f}'
            f'C{cx-s*0.15:.1f} {cy-s*0.9:.1f} {cx} {cy-s*0.6:.1f} {cx} {cy-s*0.4:.1f}'
            f'C{cx} {cy-s*0.6:.1f} {cx+s*0.15:.1f} {cy-s*0.9:.1f} {cx+s*0.5:.1f} {cy-s*0.9:.1f}'
            f'C{cx+s*1.1:.1f} {cy-s*0.9:.1f} {cx+s*1.2:.1f} {cy+s*0.1:.1f} {cx} {cy+s*0.9:.1f}Z" fill="#EE8E78"></path>')

def zz(x, y, s):
    a = s; b = s*0.7
    return (f'<path d="M{x} {y}h{a}l-{a} {a*1.1:.1f}h{a}M{x+a*1.3:.1f} {y-a*1.6:.1f}h{b:.1f}l-{b:.1f} {b*1.1:.1f}h{b:.1f}" '
            f'stroke="#7C8AB8" stroke-width="{s*0.3:.1f}" stroke-linecap="round" stroke-linejoin="round" fill="none"></path>')

def face(c, expr):
    (lx, ey), (rx, _) = c['eyes']; r = c['r']; mx, my = c['mouth']; w = c['mw']; sw = c['sw']
    out = []
    for (cx, cy) in c['cheeks']:
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{c["crx"]}" ry="{c["cry"]}" fill="#F2B8A0"></ellipse>')
    if expr == 'calm':
        for ex in (lx, rx):
            out.append(f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="{INK}"></circle>')
        out.append(f'<path d="M{mx-w} {my}Q{mx} {my+w*0.9:.1f} {mx+w} {my}" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"></path>')
    elif expr == 'happy':
        for ex in (lx, rx):
            out.append(f'<path d="M{ex-r*1.4:.1f} {ey+r*0.5:.1f}q{r*1.4:.1f} -{r*2:.1f} {r*2.8:.1f} 0" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"></path>')
        out.append(f'<path d="M{mx-w*1.15:.1f} {my-1}Q{mx} {my+w*2:.1f} {mx+w*1.15:.1f} {my-1}Z" fill="#8C4A3A" stroke="{INK}" stroke-width="{sw*0.8:.1f}" stroke-linejoin="round"></path>')
        for (sx, sy, ss) in c['sparkles']:
            out.append(star(sx, sy, ss, '#E8A87C'))
    elif expr == 'sleepy':
        for ex in (lx, rx):
            out.append(f'<path d="M{ex-r*1.4:.1f} {ey-r*0.3:.1f}q{r*1.4:.1f} {r*1.3:.1f} {r*2.8:.1f} 0" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"></path>')
        out.append(f'<ellipse cx="{mx}" cy="{my+2}" rx="{r*0.6:.1f}" ry="{r*0.8:.1f}" fill="#8C4A3A"></ellipse>')
        out.append(zz(*c['z']))
    elif expr == 'cheer':
        for ex in (lx, rx):
            out.append(f'<circle cx="{ex}" cy="{ey}" r="{r*1.3:.1f}" fill="{INK}"></circle>')
            out.append(star(round(ex+r*0.35, 1), round(ey-r*0.4, 1), round(r*0.6, 1), '#FFFFFF'))
        out.append(f'<path d="M{mx-w*1.3:.1f} {my-1}Q{mx} {my+w*1.6:.1f} {mx+w*1.3:.1f} {my-1}" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"></path>')
        cols = ['#E8A87C', '#7FAE7A']
        for i, (sx, sy, ss) in enumerate(c['sparkles']):
            out.append(star(sx, sy, ss, cols[i % 2]))
    elif expr == 'caring':
        out.append(f'<path d="M{lx-r*1.6:.1f} {ey-r*1.8:.1f}L{lx+r*1.1:.1f} {ey-r*2.7:.1f}M{rx+r*1.6:.1f} {ey-r*1.8:.1f}L{rx-r*1.1:.1f} {ey-r*2.7:.1f}" stroke="{INK}" stroke-width="{sw*0.85:.1f}" stroke-linecap="round"></path>')
        for ex in (lx, rx):
            out.append(f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="{INK}"></circle>')
            out.append(f'<circle cx="{ex+r*0.35:.1f}" cy="{ey-r*0.35:.1f}" r="{r*0.35:.1f}" fill="#FFFFFF"></circle>')
        out.append(f'<path d="M{mx-w*0.7:.1f} {my}Q{mx} {my+w*0.5:.1f} {mx+w*0.7:.1f} {my}" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"></path>')
    return ''.join(out)

SPROUT = dict(vb='0 0 160 160', sym='sprout', eyes=[(66, 100), (94, 100)], r=5, mouth=(80, 117), mw=8, sw=3,
              cheeks=[(56, 114), (104, 114)], crx=8, cry=5, sparkles=[(28, 66, 7), (134, 58, 6), (136, 128, 5)], z=(112, 52, 9))
MOCHI = dict(vb='0 0 200 200', sym='mochi', eyes=[(84, 70), (116, 70)], r=5, mouth=(100, 93), mw=6, sw=2.6,
             cheeks=[(72, 86), (128, 86)], crx=7, cry=4, sparkles=[(34, 44, 9), (170, 66, 7), (40, 120, 6)], z=(150, 34, 11))
GEN = dict(vb='0 0 200 200', sym='gen', eyes=[(88, 80), (116, 80)], r=5, mouth=(102, 93), mw=6, sw=2.6,
           cheeks=[(78, 92), (126, 92)], crx=7, cry=4, sparkles=[(30, 40, 9), (176, 112, 7), (26, 120, 6)], z=(150, 22, 11))

def mochi_extra(expr):
    paws = '<ellipse cx="80" cy="134" rx="10" ry="8" fill="#9C7250"></ellipse><ellipse cx="120" cy="134" rx="10" ry="8" fill="#9C7250"></ellipse>'
    mug = ('<rect x="86" y="122" width="28" height="24" rx="6" fill="#E8A87C"></rect>'
           '<path d="M94 116c0-5 4-5 4-10M104 116c0-5 4-5 4-10" stroke="#C9B6A0" stroke-width="2" stroke-linecap="round" fill="none"></path>')
    nose = ('<ellipse cx="100" cy="82" rx="7" ry="5" fill="#23302A"></ellipse>'
            '<path d="M78 88H62M78 94H64M122 88H138M122 94H136" stroke="#7A5A40" stroke-width="1.5" stroke-linecap="round"></path>')
    if expr == 'sleepy':
        held = ('<path d="M50 150Q100 118 150 150L152 186Q100 198 48 186Z" fill="#F6EBDA"></path>'
                '<path d="M60 160Q100 140 140 160M56 174Q100 156 144 174" stroke="#E2CDB6" stroke-width="3" fill="none"></path>'
                '<rect x="158" y="164" width="22" height="20" rx="5" fill="#E8A87C"></rect>')
    elif expr == 'caring':
        held = paws + heart(100, 134, 15)
    else:
        held = mug + paws
    return held + nose

def gen_extra(expr):
    if expr == 'calm':
        return star(164, 26, 10, '#E8A87C')
    if expr == 'caring':
        return heart(160, 112, 12)
    return ''

def sprout_extra(expr):
    if expr == 'caring':
        return heart(80, 134, 11)
    return ''

EXPRS = [('calm', '平靜', '平常待機'), ('happy', '開心', '完成照護行動'), ('sleepy', '想睡', '睡不好的早上'),
         ('cheer', '加油', '回診或檢查前一天'), ('caring', '關心', '記錄到身體不舒服')]
CHARS = [
    (SPROUT, sprout_extra, 'Sprout', '小芽', '#E9F0E2'),
    (MOCHI, mochi_extra, 'Mochi', '麻糬', '#F3E6D8'),
    (GEN, gen_extra, 'Gen', '小雲', '#E6EBF8'),
]
EXPR_ZH = {e[0]: e[1] for e in EXPRS}

defs = '''<svg width="0" height="0" style="position: absolute" aria-hidden="true" focusable="false"><defs>
      <symbol id="sprout" viewBox="0 0 160 160">
        <ellipse cx="80" cy="150" rx="44" ry="7" fill="#D3DEC8"></ellipse>
        <path d="M80 52C80 42 80 34 80 28" stroke="#3F6B4C" stroke-width="4" stroke-linecap="round" fill="none"></path>
        <path d="M80 36C66 20 48 22 44 28C56 40 70 42 80 36Z" fill="#7FAE7A"></path>
        <path d="M80 32C92 14 112 14 118 20C106 34 92 38 80 32Z" fill="#94C08C"></path>
        <path d="M36 104C36 70 56 50 80 50C104 50 124 70 124 104C124 132 104 146 80 146C56 146 36 132 36 104Z" fill="#B9D6AE"></path>
      </symbol>
      <symbol id="mochi" viewBox="0 0 200 200">
        <ellipse cx="100" cy="190" rx="62" ry="8" fill="#E2CDB6"></ellipse>
        <path d="M142 172C170 170 184 152 176 136" stroke="#9C7250" stroke-width="14" stroke-linecap="round" fill="none"></path>
        <ellipse cx="100" cy="138" rx="48" ry="50" fill="#B98A64"></ellipse>
        <ellipse cx="100" cy="146" rx="32" ry="36" fill="#EAD3B8"></ellipse>
        <ellipse cx="74" cy="182" rx="17" ry="10" fill="#9C7250"></ellipse>
        <ellipse cx="126" cy="182" rx="17" ry="10" fill="#9C7250"></ellipse>
        <rect x="59" y="167" width="30" height="13" rx="5" fill="#FBF8F2" stroke="#5E8C6A" stroke-width="2"></rect>
        <path d="M68 167v13M77 167v13" stroke="#5E8C6A" stroke-width="2"></path>
        <circle cx="60" cy="52" r="10" fill="#9C7250"></circle>
        <circle cx="140" cy="52" r="10" fill="#9C7250"></circle>
        <circle cx="100" cy="74" r="42" fill="#B98A64"></circle>
        <ellipse cx="100" cy="90" rx="25" ry="19" fill="#EAD3B8"></ellipse>
      </symbol>
      <symbol id="gen" viewBox="0 0 200 200">
        <ellipse cx="100" cy="192" rx="48" ry="6" fill="#D2D9EE"></ellipse>
        <path d="M64 150H136L130 180Q128 186 120 186H80Q72 186 70 180Z" fill="#E8A87C"></path>
        <path d="M136 158Q152 158 150 170Q148 180 132 178" stroke="#E8A87C" stroke-width="6" fill="none"></path>
        <ellipse cx="100" cy="150" rx="36" ry="6" fill="#C98A5E"></ellipse>
        <path d="M100 150C88 140 112 132 100 116" stroke="#FFFFFF" stroke-width="16" stroke-linecap="round" fill="none"></path>
        <path d="M56 96C44 96 38 84 44 74C40 60 54 48 68 54C72 36 96 30 108 44C120 34 144 40 146 58C162 60 166 80 154 90C156 104 140 112 128 106C118 118 94 118 86 108C74 114 56 110 56 96Z" fill="#FFFFFF"></path>
      </symbol>
    </defs></svg>'''



import re as _re

# Each character's body (everything except the face), drawn in its own viewBox.
BODIES = {}
for _sym in ('sprout', 'mochi', 'gen'):
    _m = _re.search(r'<symbol id="%s" viewBox="[^"]+">(.*?)</symbol>' % _sym, defs, _re.S)
    BODIES[_sym] = _m.group(1).strip()

EXTRAS = {'sprout': sprout_extra, 'mochi': mochi_extra, 'gen': gen_extra}
CHAR_DATA = {'sprout': SPROUT, 'mochi': MOCHI, 'gen': GEN}

# Plain-language descriptions used in captions and prompts.
DESC = {
    'sprout': 'Sprout, a small round egg-shaped sage green seed spirit with a dark green stem and two leaves on top, no arms or legs',
    'mochi': 'Mochi, a chubby sitting caramel brown otter with a cream belly and muzzle, small round ears, a thick tail and a white striped bandage wrap on its left knee',
    'gen': 'Gen, a puffy white cloud spirit with a face rising on a wisp of steam from a small apricot teacup',
}
EXPR_DESC = {
    'calm': 'calm gentle expression, open dot eyes, small soft smile',
    'happy': 'very happy expression, eyes closed as upward arcs, open smiling mouth, small sparkles around',
    'sleepy': 'sleepy expression, eyes closed as downward curves, small round o mouth, floating z letters',
    'cheer': 'cheering expression, big shiny eyes with star highlights, big smile, sparkles around',
    'caring': 'caring gentle expression, soft worried eyebrows, small smile, a small coral heart',
}
MOCHI_HELD = {
    'calm': 'holding a small apricot mug with steam',
    'happy': 'holding a small apricot mug with steam',
    'cheer': 'holding a small apricot mug with steam',
    'sleepy': 'wrapped in a cream blanket with its mug set down beside it',
    'caring': 'holding a small coral heart',
}


def build_svg(char, expr, bg='#F6F3EC', size=1024, fill=0.7, dy=0.0):
    """Return a standalone square SVG of one character and expression.

    fill: share of the canvas width the character's drawing box takes.
    dy:   vertical offset as a share of the canvas (positive moves down).
    """
    c = CHAR_DATA[char]
    vb = float(c['vb'].split()[2])
    s = size * fill / vb
    tx = (size - vb * s) / 2
    ty = (size - vb * s) / 2 + size * dy
    inner = BODIES[char] + EXTRAS[char](expr) + face(c, expr)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<rect width="{size}" height="{size}" fill="{bg}"/>'
            f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{inner}</g></svg>')


def caption(char, expr, bg_name):
    held = (', ' + MOCHI_HELD[expr]) if char == 'mochi' else ''
    return (f'hgflat style, hg_{char}, flat vector illustration of {DESC[char]}{held}, '
            f'{EXPR_DESC[expr]}, solid flat pastel colors, no gradients, no outlines on the body, '
            f'tiny black dot eyes and peach blush, plain {bg_name} background, centered')
