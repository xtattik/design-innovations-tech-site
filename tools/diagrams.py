"""Draw the site's diagrams (SVG) into docs/images/.

    python tools/diagrams.py
"""
from math import cos, pi, sin
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'docs' / 'images'
OR, LT, DK, INK, GR, GN = '#a8480f', '#fbe6d8', '#6e2d07', '#222', '#777', '#2d6a4f'


def text(x, y, s, size=15, anchor='middle', fill=INK, weight='normal'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{s}</text>'


def line(x1, y1, x2, y2, col=INK, w=2, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" {extra}/>'


def poly(pts, fill=LT, col=INK, w=2, extra=''):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def rect(x, y, w, h, fill=LT, col=INK, sw=2, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{col}" stroke-width="{sw}" {extra}/>'


def dim(x1, y1, x2, y2, label, off=0):
    """A size line with arrowheads. `off` moves the label off the line."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    lab = text(mx, my - 6, label, 14, fill=OR) if y1 == y2 else text(mx + (off or 8), my + 5, label, 14, 'start' if off >= 0 else 'end', OR)
    return line(x1, y1, x2, y2, OR, 1.3, 'marker-start="url(#s)" marker-end="url(#e)"') + lab


def save(name, w, h, body):
    p = OUT / f'{name}.svg'
    p.parent.mkdir(parents=True, exist_ok=True)
    defs = ('<defs>'
            f'<marker id="e" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 z" fill="{OR}"/></marker>'
            f'<marker id="s" markerWidth="8" markerHeight="8" refX="0" refY="3" orient="auto"><path d="M7,0 L0,3 L7,6 z" fill="{OR}"/></marker>'
            f'<marker id="big" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{GN}"/></marker></defs>')
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
                 f'font-family="Arial, Helvetica, sans-serif">{defs}{body}</svg>\n', encoding='utf-8', newline='\n')


def checkpoints():
    names = [('Brief', 'approved'), ('Idea', 'chosen'), ('Safe', 'to make'), ('Prototype', 'tested'), ('Finished', ''), ('Evaluated', '')]
    b = line(70, 110, 730, 110, '#d9b79f', 8)
    for i, (a, c) in enumerate(names):
        x = 70 + 132 * i
        b += f'<circle cx="{x}" cy="110" r="27" fill="{OR}"/>' + text(x, 118, i + 1, 23, fill='#fff', weight='bold')
        b += text(x, 160, a, 16, weight='bold') + text(x, 180, c, 16, weight='bold')
    b += f'<path d="M466,76 C440,22 228,22 206,72" fill="none" stroke="{GN}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#big)"/>'
    b += text(336, 24, 'Test shows a problem? Go back and change it.', 15, fill=GN)
    save('start/checkpoints', 800, 200, b)


def hierarchy():
    rows = [('Eliminate', '#2d6a4f'), ('Substitute', '#4f8a5b'), ('Isolate', '#8a9a3f'), ('Engineering controls', '#c98a1b'),
            ('Administrative controls', '#c9651b'), ('PPE', '#a83a1b')]
    b = ''
    for i, (n, c) in enumerate(rows):
        t, u = 250 - 34 * i, 250 - 34 * (i + 1)
        y = 20 + 48 * i
        b += poly([(310 - t, y), (310 + t, y), (310 + u, y + 46), (310 - u, y + 46)], c, '#fff', 1)
        if n != 'Administrative controls':
            b += text(310, y + 30, n, 17, fill='#fff', weight='bold')
        else:
            b += text(310, y + 21, 'Administrative', 15, fill='#fff', weight='bold') + text(310, y + 38, 'controls', 15, fill='#fff', weight='bold')
    b += line(600, 300, 600, 30, GN, 4, 'marker-end="url(#big)"') + text(615, 45, 'Works best', 16, 'start', GN, 'bold') + text(615, 300, 'Works least', 16, 'start', '#a83a1b', 'bold')
    save('learn/hierarchy', 720, 325, b)


C, S = cos(pi / 6), sin(pi / 6)


def iso(ox, oy, x, y, z):
    """x goes right and up, y goes left and up, z goes up."""
    return ox + (x - y) * C, oy - (x + y) * S - z


def isometric():
    b = ''
    w, d, h = 100, 70, 60
    for k in range(3):
        ox, oy = 125 + 250 * k, 215
        P = lambda x, y, z: iso(ox, oy, x, y, z)
        def L(p, q, col=INK, sw=2.5):
            return line(*P(*p), *P(*q), col, sw)
        if k == 0:
            b += line(ox - 105, oy, ox + 105, oy, GR, 1.2, 'stroke-dasharray="5 4"')
        if k < 2:
            for z in (0, h):
                b += L((0, 0, z), (w + 15, 0, z), GR, 1.3) + L((0, 0, z), (0, d + 15, z), GR, 1.3)
        if k == 0:
            b += L((0, 0, 0), (0, 0, h), OR, 4) + text(ox + 78, oy - 10, '30°', 15, fill=OR) + text(ox - 78, oy - 10, '30°', 15, fill=OR)
        if k >= 1:
            fills = [([(0, 0, 0), (w, 0, 0), (w, 0, h), (0, 0, h)], '#fbe6d8'), ([(0, 0, 0), (0, d, 0), (0, d, h), (0, 0, h)], '#f1c9ae')]
            if k == 2:
                fills.append(([(0, 0, h), (w, 0, h), (w, d, h), (0, d, h)], '#fff6ef'))
            for pts, f in fills:
                b += poly([P(*p) for p in pts], f, INK, 2.5)
        b += text(ox, 262, ['1. Upright edge, then 30° lines', '2. Mark the width and depth', '3. Close the top'][k], 15, weight='bold')
    save('workshops/isometric', 750, 280, b)


def orthographic():
    # L-shaped bracket: 80 wide, 60 high, 40 deep, 10 thick. 2 px = 1 mm.
    b = rect(90, 40, 160, 80) + rect(90, 40, 20, 80, '#f1c9ae')
    b += text(170, 28, 'Top', 16, weight='bold')
    b += poly([(90, 170), (110, 170), (110, 270), (250, 270), (250, 290), (90, 290)])
    b += text(170, 345, 'Front', 16, weight='bold')
    b += rect(320, 170, 80, 120) + line(320, 270, 400, 270)
    b += text(360, 345, 'Side', 16, weight='bold')
    b += dim(90, 318, 250, 318, '80') + dim(68, 170, 68, 290, '60', -8) + dim(272, 40, 272, 120, '40', 8) + dim(272, 270, 272, 290, '10', 8)
    for x in (90, 250):
        b += line(x, 122, x, 168, GR, 1, 'stroke-dasharray="4 4"')
    for y in (170, 290):
        b += line(254, y, 318, y, GR, 1, 'stroke-dasharray="4 4"')
    # the same bracket in 3D
    P = lambda x, y, z: iso(545, 270, x, y, z)
    for pts, f in (([(0, 0, 0), (120, 0, 0), (120, 0, 15), (15, 0, 15), (15, 0, 90), (0, 0, 90)], '#fbe6d8'),
                   ([(0, 0, 0), (0, 60, 0), (0, 60, 90), (0, 0, 90)], '#f1c9ae'),
                   ([(0, 0, 90), (15, 0, 90), (15, 60, 90), (0, 60, 90)], '#fff6ef'),
                   ([(15, 0, 15), (120, 0, 15), (120, 60, 15), (15, 60, 15)], '#fff6ef'),
                   ([(15, 0, 15), (15, 0, 90), (15, 60, 90), (15, 60, 15)], '#f6d8c3')):
        b += poly([P(*p) for p in pts], f)
    b += text(575, 345, 'The real bracket', 16, weight='bold') + text(480, 28, 'Sizes in mm', 14, fill=OR)
    save('workshops/orthographic', 700, 365, b)


def kerf():
    b = text(170, 28, 'What you draw', 17, weight='bold') + text(520, 28, 'What you get', 17, weight='bold')
    for ox, gap in ((60, 60), (410, 84)):
        l, r = ox + 110 - gap / 2, ox + 110 + gap / 2
        b += poly([(ox, 60), (l, 60), (l, 190), (r, 190), (r, 60), (ox + 220, 60), (ox + 220, 250), (ox, 250)], '#e8cfa8', '#8a6a3a', 1.5)
        if gap == 60:
            for x in (l, r):
                b += line(x, 60, x, 190, '#d22', 2.5)
            b += line(l, 190, r, 190, '#d22', 2.5)
        else:
            for x in (l, r - 12):
                b += rect(x, 60, 12, 130, '#5a4632', 'none', 0)
            b += dim(l, 215, l + 12, 215, '') + text(l - 4, 236, 'half the kerf', 14, fill=OR)
            for x in (l + 12, r - 12):
                b += line(x, 60, x, 190, '#d22', 1.5, 'stroke-dasharray="4 3"')
        b += dim(l, 50, r, 50, '3.0 mm' if gap == 60 else '3.2 mm')
    b += text(170, 280, 'Red: the path of the beam', 14) + text(520, 280, 'Dark: material burned away. Kerf = 0.2 mm (not to scale)', 14)
    save('workshops/kerf', 720, 298, b)


def extrude():
    b = ''
    for k, (ox, h) in enumerate(((150, 0), (470, 80))):
        P = lambda x, y, z: iso(ox, 240, x, y, z)
        w, d = 130, 90
        if h:
            b += poly([P(0, 0, 0), P(w, 0, 0), P(w, 0, h), P(0, 0, h)], '#fbe6d8') + poly([P(0, 0, 0), P(0, d, 0), P(0, d, h), P(0, 0, h)], '#f1c9ae')
        b += poly([P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)], '#fff6ef')
        ring = [P(w / 2 + 24 * cos(t * pi / 24), d / 2 + 24 * sin(t * pi / 24), h) for t in range(48)]
        b += poly(ring, '#fff' if not h else '#5a4632')
        b += text(ox + 18, 275, ['1. Flat sketch with sizes', '2. Extruded into a block'][k], 16, weight='bold')
    b += line(290, 175, 365, 175, GN, 4, 'marker-end="url(#big)"') + text(325, 160, 'Extrude', 15, fill=GN, weight='bold')
    b += line(640, 230, 640, 150, GN, 3, 'marker-end="url(#big)"') + text(652, 195, 'pulled up', 14, 'start', GN)
    save('workshops/extrude', 730, 295, b)


def layers():
    hook = 'M{x},60 h36 v104 h48 v-34 h36 v70 h-120 z'
    b = ''
    for k, x in enumerate((70, 420)):
        d = hook.format(x=x)
        b += f'<clipPath id="c{k}"><path d="{d}"/></clipPath><path d="{d}" fill="{LT}"/>'
        g = ''
        if k == 0:
            for i in range(1, 5):
                o = i * 7.2
                g += f'<path d="M{x + o},55 V{200 - o} H{x + 120 - o} V{125}" fill="none" stroke="#d9702f" stroke-width="1.6"/>'
        else:
            for y in range(67, 200, 7):
                g += line(x, y, x + 120, y, '#d9702f', 1.6)
        b += f'<g clip-path="url(#c{k})">{g}</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
        b += line(x + 102, 60, x + 102, 118, GN, 3.5, 'marker-end="url(#big)"') + text(x + 112, 85, 'load', 15, 'start', GN)
    b += line(414, 150, 462, 150, '#d22', 3.5, 'stroke-dasharray="6 3"') + text(408, 155, 'snaps', 15, 'end', '#d22', 'bold')
    b += text(130, 30, 'Printed lying flat: strong', 17, weight='bold') + text(480, 30, 'Printed standing up: weak', 17, weight='bold')
    b += text(130, 232, 'Lines of plastic follow the shape', 14) + text(480, 232, 'Layers cross the arm', 14)
    save('workshops/layers', 640, 250, b)


if __name__ == '__main__':
    for draw in (checkpoints, hierarchy, isometric, orthographic, kerf, extrude, layers):
        draw()
