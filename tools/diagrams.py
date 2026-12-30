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
            f'<marker id="big" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{GN}"/></marker>'
            f'<marker id="grey" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{GR}"/></marker></defs>')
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


def thinking_guide():
    names = [('Consider', 'What needs', 'to change?'), ('Collect', 'What do I have', 'to work with?'), ('Combine', 'What could', 'work together?'),
             ('Craft', 'How will I', 'make it happen?'), ('Critique', 'Did it', 'work?')]
    b = text(12, 122, 'How', 16, 'start', GR, 'bold') + text(12, 142, 'things are', 16, 'start', GR, 'bold')
    b += text(988, 122, 'How they', 16, 'end', GR, 'bold') + text(988, 142, 'should be', 16, 'end', GR, 'bold')
    b += line(92, 128, 112, 128, GR, 3, 'marker-end="url(#grey)"') + line(882, 128, 902, 128, GR, 3, 'marker-end="url(#grey)"')
    for i, (a, q, r) in enumerate(names):
        x = 122 + 154 * i
        b += rect(x, 78, 132, 100, OR, 'none', 0, 'rx="12"')
        b += text(x + 66, 109, a, 20, fill='#fff', weight='bold') + text(x + 66, 136, q, 15, fill='#fff') + text(x + 66, 156, r, 15, fill='#fff')
        if i < 4:
            b += line(x + 134, 128, x + 149, 128, GR, 3, 'marker-end="url(#grey)"')
    b += f'<path d="M804,74 C780,20 210,20 190,70" fill="none" stroke="{GN}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#big)"/>'
    b += text(497, 22, 'Something still missing? Ask what the gap is now.', 16, fill=GN)
    save('start/thinking-guide', 1000, 195, b)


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


def boxes(names, y=60, w=130, h=64, gap=50, x=20):
    """A row of labelled boxes joined by arrows. A name can have two lines, split with |."""
    b = ''
    for i, n in enumerate(names):
        bx = x + i * (w + gap)
        b += rect(bx, y, w, h, LT, OR, 2.5, 'rx="8"')
        lines = n.split('|')
        for k, t in enumerate(lines):
            b += text(bx + w / 2, y + h / 2 + 6 + (k - (len(lines) - 1) / 2) * 20, t, 16, weight='bold' if k == 0 else 'normal')
        if i < len(names) - 1:
            b += line(bx + w + 6, y + h / 2, bx + w + gap - 14, y + h / 2, GN, 3.5, 'marker-end="url(#big)"')
    return b


def double_diamond():
    b = ''
    for x, a, c, top in ((20, 'Discover', 'Define', 'Find the right problem'), (340, 'Develop', 'Deliver', 'Find the right answer')):
        b += poly([(x, 130), (x + 160, 50), (x + 160, 210)], LT, OR) + poly([(x + 160, 50), (x + 320, 130), (x + 160, 210)], '#f1c9ae', OR)
        b += text(x + 103, 136, a, 17, weight='bold') + text(x + 217, 136, c, 17, weight='bold') + text(x + 160, 30, top, 16, fill=GN, weight='bold')
        b += text(x + 85, 235, 'go wide', 14, fill=GR) + text(x + 235, 235, 'go narrow', 14, fill=GR)
    save('learn/double-diamond', 680, 250, b)


def gantt():
    jobs = [('Research and brief', 0, 1), ('Ideas', 1, 1), ('Order parts', 1, 1.5), ('Prototype', 2.5, 1), ('Test and change', 3.5, .75), ('Final version', 4.25, .75), ('Spare time', 5, 1)]
    b = ''
    for w in range(7):
        b += line(180 + 80 * w, 40, 180 + 80 * w, 50 + 34 * len(jobs), '#ccc', 1)
        if w < 6:
            b += text(220 + 80 * w, 30, f'Week {w + 1}', 14)
    for i, (n, s, d) in enumerate(jobs):
        y = 50 + 34 * i
        b += text(168, y + 18, n, 15, 'end')
        spare = n == 'Spare time'
        b += rect(180 + 80 * s, y, 80 * d, 24, '#fff' if spare else OR, OR, 2, 'rx="4"' + (' stroke-dasharray="5 4"' if spare else ''))
    save('learn/gantt', 680, 300, b)


def circular():
    b = text(150, 28, 'A line', 18, weight='bold') + text(520, 28, 'A circle', 18, weight='bold')
    for i, n in enumerate(('Take', 'Make', 'Use', 'Throw away')):
        y = 50 + 66 * i
        b += rect(85, y, 130, 40, '#eee' if i < 3 else '#d9b0a5', GR, 2, 'rx="8"') + text(150, y + 26, n, 16)
        if i < 3:
            b += line(150, y + 42, 150, y + 55, GR, 3, 'marker-end="url(#grey)"')
    b += rect(355, 125, 100, 50, LT, OR, 2.5, 'rx="8"') + text(405, 156, 'Make', 17, weight='bold')
    b += rect(585, 125, 100, 50, LT, OR, 2.5, 'rx="8"') + text(635, 156, 'Use', 17, weight='bold')
    b += line(462, 150, 572, 150, GN, 3.5, 'marker-end="url(#big)"')
    for d, x1, x2, n in ((45, 615, 425, 'Repair'), (85, 632, 408, 'Reuse'), (128, 652, 390, 'Recycle')):
        b += f'<path d="M{x1},178 C{x1},{178 + d} {x2},{178 + d} {x2},188" fill="none" stroke="{GN}" stroke-width="3" marker-end="url(#big)"/>'
        b += f'<rect x="{520 - 36}" y="{178 + d * .75 - 11:.0f}" width="72" height="20" fill="#fff"/>' + text(520, 178 + d * .75 + 5, n, 15, fill=GN, weight='bold')
    save('learn/circular', 720, 310, b)


def cad_cam():
    save('learn/cad-cam', 720, 170, boxes(['CAD|your design', 'CAM|plans the path', 'Code|for the machine', 'Machine|makes the part'], 50))


def control():
    b = boxes(['Input|senses', 'Process|decides', 'Output|acts'], 40, 150, 70, 70, 30)
    b += f'<path d="M545,114 C545,175 105,175 105,124" fill="none" stroke="{GN}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#big)"/>'
    b += text(325, 182, 'Feedback: check the result', 15, fill=GN)
    save('learn/control', 650, 195, b)


def breadboard():
    b = rect(20, 20, 560, 300, '#fbfbf7', '#999', 2, 'rx="8"')
    hole = lambda x, y: f'<circle cx="{x}" cy="{y}" r="4" fill="#555"/>'
    cols = [60 + 32 * i for i in range(16)]
    for y, c in ((45, '#d22'), (65, '#1a4fa0'), (275, '#d22'), (295, '#1a4fa0')):
        b += line(48, y, 552, y, c, 9, 'opacity=".35" stroke-linecap="round"') + ''.join(hole(x, y) for x in cols)
    for x in cols:
        for y0 in (100, 190):
            b += line(x, y0 - 2, x, y0 + 58, '#2d6a4f', 12, 'opacity=".3" stroke-linecap="round"') + ''.join(hole(x, y0 + 14 * k) for k in range(5))
    b += rect(40, 167, 520, 12, '#ddd', '#bbb', 1)
    b += text(595, 60, 'Rails: joined all', 14, 'start') + text(595, 78, 'the way along', 14, 'start')
    b += text(595, 130, 'Row of five holes:', 14, 'start') + text(595, 148, 'joined together', 14, 'start')
    b += text(595, 178, 'Gap: not joined', 14, 'start')
    save('workshops/breadboard', 730, 340, b)


def _resistor(x, y, label, vertical=False):
    w, h = (18, 54) if vertical else (54, 18)
    lab = text(x + 18, y + 5, label, 14, 'start') if vertical else text(x, y - 16, label, 14)
    return rect(x - w / 2, y - h / 2, w, h, '#fff', INK, 2.5) + lab


def _led(x, y):
    b = poly([(x - 13, y - 14), (x - 13, y + 14), (x + 12, y)], '#ffd9d9', '#d22', 2.5) + line(x + 12, y - 14, x + 12, y + 14, '#d22', 3)
    for d in (0, 11):
        b += line(x - 2 + d, y - 19, x + 8 + d, y - 33, '#d22', 2)
    return b + text(x, y + 34, 'LED', 14) + text(x - 26, y + 18, '+', 16)


def _uno(pins, h):
    b = rect(20, 30, 130, h, '#e3f0f3', '#2b6f80', 2.5, 'rx="8"') + text(75, 60, 'Arduino', 16, weight='bold')
    for y, n in pins:
        b += f'<circle cx="150" cy="{y}" r="5" fill="#2b6f80"/>' + text(138, y + 5, n, 14, 'end', weight='bold')
    return b


def _led_circuit(top, bottom):
    b = line(150, top, 450, top) + line(450, top, 450, bottom) + line(450, bottom, 150, bottom)
    return b + _resistor(240, top, '220 \u03a9') + _led(350, top)


def circuits():
    save('workshops/circuit-led', 480, 210, _led_circuit(85, 170) + _uno([(85, 'Pin 9'), (170, 'GND')], 160))
    b = _led_circuit(85, 230) + line(150, 160, 230, 160) + line(290, 160, 380, 160) + line(380, 160, 380, 230)
    b += f'<circle cx="230" cy="160" r="4" fill="{INK}"/><circle cx="290" cy="160" r="4" fill="{INK}"/><circle cx="380" cy="230" r="5" fill="{INK}"/>'
    b += line(228, 146, 292, 146, INK, 3) + line(260, 146, 260, 134, INK, 3) + text(260, 184, 'Button', 14)
    save('workshops/circuit-button', 480, 265, b + _uno([(85, 'Pin 9'), (160, 'Pin 2'), (230, 'GND')], 220))
    b = _led_circuit(85, 330) + line(150, 150, 300, 150) + line(300, 150, 300, 330) + line(150, 235, 300, 235)
    b += rect(291, 165, 18, 50, '#fff3c4', INK, 2.5) + text(320, 186, 'Light sensor', 14, 'start') + text(320, 203, '(LDR)', 14, 'start')
    b += _resistor(300, 285, '10 k\u03a9', True) + ''.join(f'<circle cx="300" cy="{y}" r="5" fill="{INK}"/>' for y in (235, 330))
    save('workshops/circuit-ldr', 480, 365, b + _uno([(85, 'Pin 9'), (150, '5V'), (235, 'A0'), (330, 'GND')], 320))


def slicer_steps():
    save('workshops/slicer-steps', 900, 170, boxes(['Import|STL or 3MF', 'Turn it|best way up', 'Supports|if it needs them', 'Slice|fix warnings', 'Export|G-code'], 50, 136, 68, 46, 18))


def supports():
    b = ''
    for k, (x, title, note) in enumerate(((30, 'No supports', 'The arm droops'), (330, 'Normal', 'Straight up under the arm'), (630, 'Tree', 'Branches from a trunk'))):
        b += text(x + 110, 28, title, 18, weight='bold') + text(x + 110, 282, note, 15)
        b += line(x - 10, 250, x + 230, 250, GR, 5)
        arm = f'M{x},248 V60 H{x + 210} V95 H{x + 50} V248 Z' if k else f'M{x},248 V60 H{x + 120} C{x + 175},62 {x + 200},85 {x + 208},128 L{x + 180},136 C{x + 165},108 {x + 140},97 {x + 50},95 V248 Z'
        b += f'<path d="{arm}" fill="{LT}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
        if k == 0:
            for i, y in ((70, 104), (105, 108), (140, 116)):
                b += f'<path d="M{x + i},{y - 6} q8,{26} 16,2" fill="none" stroke="#d22" stroke-width="2.5"/>'
        elif k == 1:
            for i in range(10):
                b += line(x + 66 + 15 * i, 98, x + 66 + 15 * i, 246, GN, 3)
        else:
            b += f'<path d="M{x + 135},246 V180 M{x + 135},205 L{x + 85},130 V98 M{x + 135},180 L{x + 120},135 V98 M{x + 135},180 L{x + 155},135 V98 M{x + 135},205 L{x + 195},130 V98" fill="none" stroke="{GN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    save('workshops/supports', 890, 300, b)


def card_strength():
    names = ['Fold it', 'Turn the ridges', 'Layer it', 'Make triangles', 'Slot it']
    b = ''.join(text((90, 270, 460, 645, 830)[i], 28, n, 17, weight='bold') for i, n in enumerate(names))
    b += poly([(30, 160), (60, 100), (120, 70), (90, 130)], LT) + poly([(60, 100), (120, 70), (150, 130), (90, 160)], '#f1c9ae')
    b += rect(220, 70, 100, 100) + ''.join(line(230 + 10 * i, 72, 230 + 10 * i, 168, '#d9702f', 1.6) for i in range(9))
    b += line(270, 38, 270, 62, GN, 3.5, 'marker-end="url(#big)"')
    b += rect(400, 95, 95, 75) + ''.join(line(410 + 11 * i, 97, 410 + 11 * i, 168, '#d9702f', 1.6) for i in range(8))
    b += rect(425, 70, 95, 75, '#f1c9ae') + ''.join(line(427, 80 + 11 * i, 518, 80 + 11 * i, '#d9702f', 1.6) for i in range(6))
    b += poly([(565, 170), (583, 90), (643, 90), (625, 170)], 'none', '#d22', 5) + poly([(655, 170), (690, 90), (725, 170)], 'none', GN, 5)
    b += rect(750, 70, 60, 100) + rect(776, 118, 8, 53, '#fff')
    b += rect(850, 70, 60, 100, '#f1c9ae') + rect(876, 69, 8, 53, '#fff')
    b += line(816, 120, 834, 120, GN, 3.5, 'marker-end="url(#big)"')
    for i, (a, c) in enumerate((('A fold makes', 'a stiff edge'), ('Ridges run up', 'and down'), ('Ridges cross', 'each other'), ('A square leans.', 'A triangle can\'t'), ('Half-way slots', 'slide together'))):
        b += text((90, 270, 460, 645, 830)[i], 200, a, 15) + text((90, 270, 460, 645, 830)[i], 219, c, 15)
    save('workshops/card-strength', 930, 235, b)


def caliper():
    b = ''
    for x, t, n in ((30, 'Outside', 'Big jaws, around it'), (300, 'Inside', 'Small jaws, in the hole'), (570, 'Depth', 'Thin rod, down the hole')):
        b += text(x + 110, 28, t, 18, weight='bold') + text(x + 110, 262, n, 15)
    s = '#d8dde0'
    # outside: the part sits between the jaws
    b += rect(40, 70, 200, 24, s) + poly([(60, 94), (84, 94), (84, 190), (76, 190), (60, 130)], s) + poly([(156, 94), (180, 94), (180, 130), (164, 190), (156, 190)], s)
    b += rect(86, 125, 68, 50, LT, OR, 2.5) + dim(86, 215, 154, 215, 'size')
    # inside: the jaws push outwards on a hole
    b += rect(310, 180, 200, 24, s) + poly([(360, 180), (360, 110), (368, 110), (384, 180)], s) + poly([(460, 180), (460, 110), (452, 110), (436, 180)], s)
    b += rect(315, 85, 43, 60, LT, OR, 2.5) + rect(462, 85, 43, 60, LT, OR, 2.5) + dim(360, 75, 460, 75, 'size')
    # depth: the end of the beam rests on the top
    b += rect(655, 40, 50, 60, s) + rect(676, 100, 8, 88, s)
    b += f'<path d="M600,102 H660 V190 H700 V102 H760 V225 H600 Z" fill="{LT}" stroke="{OR}" stroke-width="2.5"/>' + dim(775, 102, 775, 190, 'size')
    save('workshops/caliper', 830, 280, b)


def cad_tools():
    b = ''
    for i, (n, c) in enumerate((('Revolve', 'spin it round'), ('Fillet', 'round the edge'), ('Chamfer', 'slope the edge'), ('Shell', 'hollow it out'), ('Pattern', 'copy in a row'))):
        b += text(90 + 180 * i, 28, n, 18, weight='bold') + text(90 + 180 * i, 200, c, 15)
    b += line(35, 50, 35, 175, GN, 2.5, 'stroke-dasharray="7 5"') + poly([(35, 70), (52, 70), (52, 125), (68, 160), (35, 160)], '#f1c9ae', OR)
    b += line(76, 115, 92, 115, GN, 3.5, 'marker-end="url(#big)"')
    b += f'<path d="M112,70 V125 L96,160 A32,9 0 0 0 160,160 L146,125 V70" fill="{LT}" stroke="{INK}" stroke-width="2"/><ellipse cx="129" cy="70" rx="17" ry="5" fill="#f1c9ae" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M220,165 V65 H285 A35,35 0 0 1 320,100 V165 Z" fill="{LT}" stroke="{INK}" stroke-width="2"/><path d="M285,65 A35,35 0 0 1 320,100" fill="none" stroke="{OR}" stroke-width="5"/>'
    b += poly([(400, 165), (400, 65), (465, 65), (500, 100), (500, 165)]) + line(465, 65, 500, 100, OR, 5)
    b += f'<path d="M580,65 V165 H680 V65 H668 V153 H592 V65 Z" fill="{LT}" stroke="{INK}" stroke-width="2"/>'
    b += rect(740, 85, 140, 60) + ''.join(f'<circle cx="{762 + 32 * k}" cy="115" r="10" fill="{"#fff" if k else "#f1c9ae"}" stroke="{INK if k else OR}" stroke-width="{2 if k else 4}"/>' for k in range(4))
    save('workshops/cad-tools', 900, 215, b)


def laser_modes():
    b = ''
    for x, n, c in ((30, 'Cut', 'All the way through'), (270, 'Score', 'A thin line on top'), (510, 'Engrave', 'A wide, shallow area')):
        b += text(x + 90, 28, n, 18, weight='bold') + text(x + 90, 190, c, 15)
    b += rect(30, 90, 86, 60) + rect(124, 90, 86, 60) + rect(270, 90, 180, 60) + poly([(356, 89), (360, 102), (364, 89)], '#fff', INK, 2)
    b += line(357, 89, 363, 89, '#fff', 3)
    b += f'<path d="M510,90 H555 V108 H645 V90 H690 V150 H510 Z" fill="{LT}" stroke="{INK}" stroke-width="2"/><path d="M556,108 H644" stroke="{DK}" stroke-width="5"/>'
    b += line(120, 45, 120, 148, '#d22', 3) + line(360, 45, 360, 98, '#d22', 3) + ''.join(line(x, 45, x, 104, '#d22', 2) for x in range(565, 640, 14))
    b += text(720, 125, 'Side view', 14, 'start', GR) + text(128, 58, 'laser', 14, 'start', '#d22')
    save('workshops/laser-modes', 800, 205, b)


if __name__ == '__main__':
    for draw in (checkpoints, thinking_guide, hierarchy, isometric, orthographic, kerf, extrude, layers,
                 double_diamond, gantt, circular, cad_cam, control, breadboard, circuits,
                 slicer_steps, supports, card_strength, caliper, cad_tools, laser_modes):
        draw()
