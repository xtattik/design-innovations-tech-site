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


def creative_cycle():
    """The Creative Cycle. Each part has the colour that it has in the project portfolio."""
    parts = [('Consider', 'What is the problem,', 'and why is it one?', '#1f5f8b', 60, 50), ('Combine', 'Could this work? Do I', 'have what I need?', '#2d6a4f', 540, 50),
             ('Craft', 'How will I make the', 'solution happen?', OR, 540, 270), ('Critique', 'How well has the', 'solution worked?', '#6a3d8f', 60, 270)]
    b = ''
    for i, (name, q, r, col, x, y) in enumerate(parts):
        b += rect(x, y, 230, 120, col, 'none', 0, 'rx="16"') + text(x + 115, y + 40, f'{i + 1}. {name}', 24, fill='#fff', weight='bold')
        b += text(x + 115, y + 72, q, 17, fill='#fff') + text(x + 115, y + 95, r, 17, fill='#fff')
    big = 'marker-end="url(#grey)"'
    b += line(300, 110, 522, 110, GR, 5, big) + line(655, 180, 655, 252, GR, 5, big) + line(530, 330, 308, 330, GR, 5, big) + line(175, 260, 175, 188, GR, 5, big)
    dash = 'stroke-dasharray="7 5" marker-end="url(#big)"'
    b += line(296, 278, 526, 172, GN, 3, dash) + f'<path d="M200,396 C240,440 590,440 630,400" fill="none" stroke="{GN}" stroke-width="3" {dash}/>'
    b += text(190, 232, 'Go around again', 17, 'start', fill=GR, weight='bold') + text(415, 452, 'Or go straight back to the part that can help', 17, fill=GN, weight='bold')
    save('start/creative-cycle', 830, 465, b)


def look_underneath():
    """What people argue about, what each of them is worried about, and what they both want."""
    b = text(120, 30, 'What you hear', 16, 'start', GR, 'bold') + text(120, 185, "What's underneath", 16, 'start', GR, 'bold')
    for x, say, worry, more in ((60, '"3D print it!"', 'A glued box might', 'break if it falls'), (420, '"Laser cut it!"', 'The printer queue is long.', 'We might not finish')):
        b += rect(x, 45, 280, 65, OR, 'none', 0, 'rx="14"') + text(x + 140, 85, say, 21, fill='#fff', weight='bold')
        b += rect(x, 200, 280, 80, LT, OR, 2, 'rx="14"') + text(x + 140, 235, worry, 18) + text(x + 140, 260, more, 18)
        b += line(x + 140, 284, 380 + (x - 240) * .35, 322, GN, 3, 'marker-end="url(#big)"')
    b += line(20, 148, 740, 148, GR, 2, 'stroke-dasharray="8 6"')
    b += rect(150, 330, 460, 55, '#e3efe8', GN, 2, 'rx="14"') + text(380, 364, 'Both want a case that is ready, and doesn\'t break', 18, fill=GN, weight='bold')
    save('start/look-underneath', 760, 400, b)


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
    """An L-shaped bracket: 80 wide, 60 high, 40 deep, 10 thick. Each direction has one colour, in the flat views and in 3D."""
    top, front, side = '#d9ebe0', '#f8cfb0', '#cfe1ef'
    s, x, ty, fy, sx = 2.5, 90, 45, 205, 390  # pixels per mm, left edge, top of the top view, top of the front view, left of the side view
    r, base = x + 80 * s, fy + 60 * s
    b = ''
    for px, y1 in ((x, fy), (x + 10 * s, fy), (r, base - 10 * s)):
        b += line(px, ty + 40 * s, px, y1, GR, 1, 'stroke-dasharray="4 4"')
    for y, x1 in ((fy, x + 10 * s), (base - 10 * s, r), (base, r)):
        b += line(x1, y, sx, y, GR, 1, 'stroke-dasharray="4 4"')
    b += rect(x, ty, 80 * s, 40 * s, top) + line(x + 10 * s, ty, x + 10 * s, ty + 40 * s)
    b += poly([(x, fy), (x + 10 * s, fy), (x + 10 * s, base - 10 * s), (r, base - 10 * s), (r, base), (x, base)], front)
    b += rect(sx, fy, 40 * s, 60 * s, side) + line(sx, base - 10 * s, sx + 40 * s, base - 10 * s)
    b += text(x + 40 * s, 32, 'Top', 17, weight='bold') + text(x + 40 * s, 420, 'Front', 17, weight='bold') + text(sx + 20 * s, 420, 'Side', 17, weight='bold')
    b += dim(x, 388, r, 388, '80') + dim(66, fy, 66, base, '60', -8) + dim(r + 22, ty, r + 22, ty + 40 * s, '40', 8)
    b += dim(r + 22, base - 10 * s, r + 22, base, '10', 8) + dim(x, fy - 14, x + 10 * s, fy - 14, '10')
    # The same bracket in 3D, from the front and the right, so that we see exactly the faces that the flat views show.
    k = 2.1
    P = lambda a, d, h: iso(725, 365, d * k, (80 - a) * k, h * k)
    for pts, f in (([(0, 0, 60), (10, 0, 60), (10, 40, 60), (0, 40, 60)], top), ([(10, 0, 10), (80, 0, 10), (80, 40, 10), (10, 40, 10)], top),
                   ([(10, 0, 10), (10, 40, 10), (10, 40, 60), (10, 0, 60)], side), ([(80, 0, 0), (80, 40, 0), (80, 40, 10), (80, 0, 10)], side),
                   ([(0, 0, 0), (80, 0, 0), (80, 0, 10), (10, 0, 10), (10, 0, 60), (0, 0, 60)], front)):
        b += poly([P(*q) for q in pts], f)
    for (x1, y1), (x2, y2), (lx, ly), name in (((722, 120), (722, 245), (722, 110), 'Top'), ((590, 375), (632, 335), (580, 394), 'Front'), ((815, 385), (776, 352), (825, 404), 'Side')):
        b += line(x1, y1, x2, y2, GR, 2.5, 'marker-end="url(#grey)"') + text(lx, ly, name, 17, weight='bold')
    b += text(690, 32, 'The same bracket in 3D', 17, weight='bold') + text(690, 55, 'The arrows show where you look from', 15, fill=GR) + text(440, 32, 'Sizes in mm', 15, fill=OR)
    save('workshops/orthographic', 860, 435, b)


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


def iterations():
    b = ''
    for n, (t, r) in enumerate((('Version 1: card', 'The gap is too small'), ('Version 2: plywood', 'It snaps at the corner'), ('Version 3: two layers', 'It holds. Felt on top'))):
        x, y, g = 30 + 270 * n, 70, 40 if n else 24
        b += text(x + 100, 26, t, 17, weight='bold') + text(x + 100, 255, r, 15, fill=GN if n == 2 else '#b3261e', weight='bold')
        desk = x + 22 if n else x + 122
        b += rect(desk, 88, x + 200 - desk, 36, '#e3d3c2', GR, 2) + text(x + 160, 111, 'desk', 14)
        # A clip that grips the edge of the desk, with a hook for the bag below it
        d = 'M{x},{y} h110 v16 h-92 v{g} h72 v16 h-72 v46 h36 v-18 h16 v34 h-70 Z'
        if n == 2:
            b += f'<path d="{d.format(x=x + 7, y=y - 7, g=g)}" fill="#f1c9ae" stroke="{OR}" stroke-width="2.5" stroke-linejoin="round"/>'
        b += f'<path d="{d.format(x=x, y=y, g=g)}" fill="{LT}" stroke="{OR}" stroke-width="2.5" stroke-linejoin="round"/>'
        if n == 1:
            b += f'<path d="M{x - 4},{y - 6} l9,9 l-2,6 l9,2 l7,7" fill="none" stroke="#d22" stroke-width="4"/>'
        if n == 2:
            b += line(x + 20, y + 17, x + 108, y + 17, GN, 5)
        if n < 2:
            b += line(x + 212, 165, x + 242, 165, GN, 3.5, 'marker-end="url(#big)"')
    save('learn/iterations', 800, 272, b)


def drawing_types():
    b = ''
    for i, (n, c) in enumerate((('Thumbnail', 'fast ideas'), ('Isometric', 'looks 3D'), ('Orthographic', 'exact sizes'), ('Exploded', 'how it fits together'))):
        b += text(100 + 200 * i, 28, n, 18, weight='bold') + text(100 + 200 * i, 250, c, 15)
    b += f'<path d="M58,120 C80,116 112,122 140,117 C143,140 138,170 141,196 C112,199 84,193 59,197 C61,170 55,146 58,120 M50,102 C85,97 118,103 150,98 C150,106 151,112 149,118 C118,122 82,116 51,121 Z" fill="none" stroke="{INK}" stroke-width="2.2"/>'

    def box(x, y, h, s=46, fills=(LT, '#f1c9ae', '#fff')):
        t = s * .5
        return (poly([(x - s * .87, y), (x, y + t), (x, y + t + h), (x - s * .87, y + h)], fills[0]) + poly([(x + s * .87, y), (x, y + t), (x, y + t + h), (x + s * .87, y + h)], fills[1])
                + poly([(x, y - t), (x + s * .87, y), (x, y + t), (x - s * .87, y)], fills[2]))
    b += box(300, 118, 67) + box(300, 104, 14, 52)
    b += rect(425, 90, 66, 12) + rect(430, 102, 56, 56) + text(458, 78, 'front', 14, fill=GR) + rect(510, 90, 66, 12) + rect(515, 102, 56, 56) + text(543, 78, 'side', 14, fill=GR)
    b += dim(430, 185, 486, 185, '56') + dim(585, 90, 585, 158, '68')
    b += line(700, 105, 700, 160, GR, 2, 'stroke-dasharray="6 5"') + box(700, 160, 50) + line(700, 95, 700, 150, GR, 2, 'stroke-dasharray="6 5"') + box(700, 78, 14, 52)
    save('learn/drawing-types', 800, 265, b)


def process_families():
    b = ''
    for i, (n, c) in enumerate((('Cutting away', 'remove what you don\'t need'), ('Adding', 'build it up'), ('Forming', 'change the shape'), ('Joining', 'put parts together'))):
        b += text(110 + 215 * i, 28, n, 18, weight='bold') + text(110 + 215 * i, 205, c, 15)
    b += rect(45, 70, 130, 90, '#fff', GR, 2, 'stroke-dasharray="6 5"') + poly([(45, 160), (45, 105), (100, 105), (100, 135), (175, 135), (175, 160)])
    b += ''.join(rect(275 + (i // 3) * 14, 146 - 15 * i, 100 - (i // 3) * 28, 15, LT if i % 2 else '#f1c9ae', INK, 1.6) for i in range(6)) + line(325, 38, 325, 60, GN, 3.5, 'marker-end="url(#big)"')
    b += rect(480, 78, 120, 14, '#fff', GR, 2, 'stroke-dasharray="6 5"') + f'<path d="M480,158 V144 H540 Q556,144 556,128 V92 H570 V134 Q570,158 546,158 Z" fill="{LT}" stroke="{INK}" stroke-width="2"/>'
    b += rect(690, 105, 85, 30) + rect(745, 75, 30, 90, '#f1c9ae') + ''.join(f'<circle cx="760" cy="{y}" r="4.5" fill="{INK}"/>' for y in (112, 128))
    save('learn/process-families', 865, 222, b)


def handles():
    b = text(130, 28, 'Round knob', 18, weight='bold') + text(420, 28, 'Lever', 18, weight='bold')
    for x in (60, 350):
        b += rect(x, 45, 140, 170, '#f4ece4', GR, 2)
    b += f'<circle cx="165" cy="130" r="22" fill="{OR}"/><path d="M137,112 A34,34 0 0 1 193,112" fill="none" stroke="{GN}" stroke-width="3" marker-end="url(#big)"/>'
    b += f'<circle cx="460" cy="130" r="13" fill="{OR}"/>' + rect(385, 123, 78, 14, OR, 'none', 0, 'rx="7"') + line(398, 88, 398, 112, GN, 3.5, 'marker-end="url(#big)"')
    b += text(130, 243, 'Grip it and twist it.', 15) + text(130, 262, 'Needs a strong, dry hand', 15) + text(420, 243, 'Push it down.', 15) + text(420, 262, 'A fist or an elbow works', 15)
    save('learn/handles', 560, 280, b)


def break_even():
    X, Y = (lambda n: 70 + 12 * n), (lambda d: 290 - 1.5 * d)
    b = poly([(X(12), Y(48)), (X(40), Y(160)), (X(40), Y(90))], '#dcebe3', 'none', 0) + poly([(X(0), Y(0)), (X(0), Y(30)), (X(12), Y(48))], '#f8d9d4', 'none', 0)
    for d in range(0, 161, 40):
        b += line(X(0), Y(d), X(40), Y(d), '#ddd', 1) + text(62, Y(d) + 5, f'${d}', 14, 'end')
    b += line(X(0), Y(0), X(40), Y(0)) + line(X(0), Y(0), X(0), Y(160)) + ''.join(text(X(n), 310, n, 14) for n in range(0, 41, 10)) + text(X(20), 333, 'Key rings sold', 15)
    b += line(X(0), Y(30), X(40), Y(90), '#b3261e', 3.5) + line(X(0), Y(0), X(40), Y(160), GN, 3.5)
    b += text(X(40) + 8, Y(160) + 5, 'Money in', 15, 'start', GN, 'bold') + text(X(40) + 8, Y(90) + 5, 'Costs', 15, 'start', '#b3261e', 'bold')
    b += f'<circle cx="{X(12)}" cy="{Y(48)}" r="7" fill="{OR}"/>' + text(X(12) - 42, Y(48) - 34, 'Break-even:', 15, weight='bold') + text(X(12) - 42, Y(48) - 16, '12 key rings', 15, weight='bold')
    b += text(X(32), Y(98) + 5, 'profit', 15, fill=GN, weight='bold')
    save('learn/break-even', 640, 345, b)


def futures():
    b = poly([(80, 140), (560, 20), (560, 260)], '#f7efe8', GR, 2) + poly([(80, 140), (560, 145), (560, 205)], '#e6e6e6', GR, 2) + poly([(80, 140), (560, 60), (560, 110)], '#dcebe3', GN, 2.5)
    b += f'<circle cx="80" cy="140" r="9" fill="{OR}"/>' + text(66, 145, 'Now', 16, 'end', weight='bold')
    b += text(572, 38, 'Possible: what else could happen?', 15, 'start') + text(572, 90, 'Preferred: what do we want?', 15, 'start', GN, 'bold') + text(572, 180, 'Probable: if nothing changes', 15, 'start')
    b += line(560, 278, 100, 278, GN, 3, 'marker-end="url(#big)" stroke-dasharray="7 5"') + text(330, 302, 'Work backwards from the future you want', 15, fill=GN)
    save('learn/futures', 815, 315, b)


def hand_sizes():
    s = lambda pts, w: f'<path d="{pts}" fill="none" stroke="{INK}" stroke-width="{w + 4}" stroke-linecap="round" stroke-linejoin="round"/>'
    f = lambda pts, w: f'<path d="{pts}" fill="none" stroke="{LT}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    parts = [('M118,190 L108,88', 22), ('M144,185 L142,62', 23), ('M171,185 L174,76', 22), ('M196,192 L206,112', 19), ('M118,250 L62,186', 24)]
    palm = 'M107,185 H206 L200,262 Q196,285 186,300 V330 H128 V300 Q110,280 107,250 Z'
    b = ''.join(s(*p) for p in parts) + f'<path d="{palm}" fill="{LT}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + ''.join(f(*p) for p in parts)
    b += f'<path d="{palm}" fill="{LT}"/>' + line(128, 304, 186, 304, GR, 2)
    b += dim(255, 50, 255, 304, 'hand length', 10) + line(150, 50, 250, 50, OR, 1, 'stroke-dasharray="4 4"') + line(190, 304, 250, 304, OR, 1, 'stroke-dasharray="4 4"')
    b += dim(106, 205, 207, 205, 'palm width')
    b += f'<circle cx="480" cy="180" r="52" fill="#f1c9ae" stroke="{OR}" stroke-width="2.5"/>' + dim(428, 180, 532, 180, 'grip')
    b += f'<path d="M520,262 C430,275 392,215 408,160 C418,122 446,108 474,110" fill="none" stroke="{INK}" stroke-width="28" stroke-linecap="round"/><path d="M520,262 C430,275 392,215 408,160 C418,122 446,108 474,110" fill="none" stroke="{LT}" stroke-width="24" stroke-linecap="round"/>'
    b += f'<path d="M520,262 C566,240 570,150 545,128 C532,114 518,110 504,110" fill="none" stroke="{INK}" stroke-width="28" stroke-linecap="round"/><path d="M522,262 C566,240 570,150 545,128 C532,114 518,110 504,110" fill="none" stroke="{LT}" stroke-width="24" stroke-linecap="round"/>'
    b += text(485, 320, 'Thumb and finger just touch', 15) + text(160, 28, 'Flat hand', 17, weight='bold') + text(485, 28, 'Around a tube', 17, weight='bold')
    save('learn/hand-sizes', 640, 345, b)


def sneaker_ip():
    b = f'<path d="M210,205 C205,160 208,120 222,92 C250,108 280,106 300,92 C330,135 370,160 430,170 C462,176 474,190 472,208 Z" fill="{LT}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<path d="M204,206 H474 Q482,236 460,238 H222 Q200,238 204,206 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' + rect(222, 214, 70, 17, '#f1c9ae', OR, 2, 'rx="8"')
    b += ''.join(line(300 + 22 * i, 116 + 17 * i, 322 + 22 * i, 100 + 19 * i, INK, 3) for i in range(4)) + f'<circle cx="262" cy="160" r="19" fill="{OR}"/>' + text(262, 166, 'Z', 18, fill='#fff', weight='bold')
    for x1, y1, x2, y2, a, c, t in ((178, 150, 240, 158, 'Trade mark', 'the logo', 170), (178, 240, 220, 226, 'Patent', 'how the cushion works', 170)):
        b += line(x1, y1, x2, y2, GR, 2) + text(t, y1 - 2, a, 16, 'end', weight='bold') + text(t, y1 + 17, c, 15, 'end')
    b += line(500, 150, 425, 166, GR, 2) + text(508, 148, 'Registered design', 16, 'start', weight='bold') + text(508, 167, 'how the shoe looks', 15, 'start')
    b += rect(500, 205, 90, 52, '#fff', INK, 2) + text(545, 236, 'Advert', 15) + text(602, 226, 'Copyright', 16, 'start', weight='bold') + text(602, 245, 'words and photos', 15, 'start')
    save('learn/sneaker-ip', 735, 205, f'<g transform="translate(0,-68)">{b}</g>')



def journey():
    steps = [('Walk', 'Is it safe', 'and shady?'), ('Wait', 'Do I know', 'how long?'), ('Ride', 'Is there', 'room for me?'), ('Change', 'Which way', 'now?'), ('Walk', 'Am I nearly', 'there?')]
    b = ''
    for i, (name, q, r) in enumerate(steps):
        x = 10 + i * 158
        b += poly([(x, 15), (x + 128, 15), (x + 150, 50), (x + 128, 85), (x, 85), (x + 22, 50)], OR if name == 'Ride' else LT, DK, 2)
        b += text(x + 75, 57, name, 20, fill='#fff' if name == 'Ride' else DK, weight='bold') + text(x + 70, 115, q, 16) + text(x + 70, 136, r, 16)
    save('projects/journey', 800, 150, b)


def event_plan():
    b = rect(40, 30, 700, 370, '#fff', INK, 4)
    b += poly([(40, 185), (740, 185), (740, 245), (40, 245)], '#eee', '#eee', 0) + poly([(180, 90), (225, 90), (225, 340), (180, 340)], '#eee', '#eee', 0)
    b += line(40, 187, 40, 243, '#fff', 8) + line(740, 187, 740, 243, '#fff', 8)
    b += line(5, 215, 100, 215, GN, 4, 'marker-end="url(#big)"') + text(70, 175, 'Entry', 17, weight='bold', fill=GN)
    b += line(690, 215, 785, 215, GN, 4, 'marker-end="url(#big)"') + text(700, 175, 'Exit 2', 17, weight='bold', fill=GN)
    for x, y, w, h, a, c in ((60, 260, 105, 60, 'Information', 'and help'), (60, 60, 105, 70, 'Quiet space', 'with seats'), (300, 50, 260, 120, 'Main activity', 'with spaces for wheelchairs'),
                             (600, 50, 120, 90, 'Stage and', 'speakers'), (250, 275, 150, 80, 'Food', 'and water'), (425, 275, 130, 80, 'Toilets', 'step-free'), (580, 275, 140, 80, 'Bins', 'sorted, with signs')):
        b += rect(x, y, w, h, LT, OR, 2, 'rx="6"') + text(x + w / 2, y + h / 2 - 3, a, 16, weight='bold') + text(x + w / 2, y + h / 2 + 17, c, 14 if w < 200 else 15)
    b += text(390, 222, 'Wide, clear path with no steps', 17, fill='#444')
    save('projects/event-plan', 800, 420, b)


def risk_grid():
    """Likelihood down the side, how bad along the top. The arrow is the drilling example on the page."""
    col = {'Low': ('#2d8a4f', '#fff'), 'Medium': ('#ffe34d', INK), 'High': ('#f0a02c', INK), 'Extreme': ('#c6281e', '#fff')}
    rows = [('Almost certain', 'M H H E E'), ('Likely', 'M M H H E'), ('Possible', 'L M M H H'), ('Unlikely', 'L L M M H'), ('Rare', 'L L L M M')]
    names = {n[0]: n for n in col}
    b = text(465, 24, 'How bad could it be?', 18, weight='bold') + text(75, 70, 'How likely is it?', 18, weight='bold')
    for i in range(5):
        b += text(215 + 125 * i, 54, f'Level {i + 1}', 17, weight='bold')
    b += text(215, 74, 'least serious', 14, fill=GR) + text(715, 74, 'worst', 14, fill=GR)
    for r, (n, cells) in enumerate(rows):
        y = 85 + 58 * r
        b += text(140, y + 35, n, 17, 'end', weight='bold')
        for c, k in enumerate(cells.split()):
            fill, ink = col[names[k]]
            b += rect(153 + 125 * c, y, 125, 58, fill, '#fff', 3) + text(215 + 125 * c, y + 35, names[k], 18, fill=ink, weight='bold')
    b += f'<circle cx="543" cy="172" r="9" fill="#fff" stroke="{INK}" stroke-width="3"/>' + line(543, 182, 543, 330, INK, 4)
    b += f'<path d="M534,326 h18 l-9,15 Z" fill="{INK}"/>'
    save('learn/risk-grid', 790, 385, b)


def material_words():
    """Strong, stiff, tough and brittle: the same kinds of test on different materials."""
    b = ''
    for i, (n, c, d) in enumerate((('Strong', 'takes a big load', 'before it breaks'), ('Stiff', 'hardly bends', 'when you push it'), ('Tough', 'survives a knock', 'or a drop'), ('Brittle', 'snaps suddenly,', 'without bending first'))):
        x = 105 + 205 * i
        b += text(x, 28, n, 20, weight='bold') + text(x, 212, c, 16) + text(x, 234, d, 16)
    b += line(50, 52, 160, 52, GR, 7) + line(105, 55, 105, 102, OR, 5) + rect(65, 102, 80, 66, '#f1c9ae') + text(105, 142, '100 kg', 18, weight='bold')
    for x in (262, 348):
        b += poly([(x, 130), (x - 13, 168), (x + 13, 168)], '#ddd', GR)
    b += rect(238, 117, 144, 13) + line(310, 58, 310, 108, GN, 5, 'marker-end="url(#big)"')
    b += line(440, 170, 592, 170, GR, 4) + f'<circle cx="516" cy="140" r="27" fill="{LT}" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M462,80 Q490,70 508,104" fill="none" stroke="{GN}" stroke-width="4" stroke-dasharray="7 5" marker-end="url(#big)"/>'
    b += f'<path d="M548,130 Q556,140 548,152 M560,124 Q572,140 560,158" fill="none" stroke="{GR}" stroke-width="2.5"/>'
    for x in (677, 763):
        b += poly([(x, 130), (x - 13, 168), (x + 13, 168)], '#ddd', GR)
    b += poly([(650, 117), (712, 127), (719, 133), (711, 140), (650, 130)]) + poly([(790, 117), (729, 127), (734, 134), (727, 141), (790, 130)]) + line(720, 58, 720, 106, GN, 5, 'marker-end="url(#big)"')
    save('learn/material-words', 830, 250, b)


def percentiles():
    """How many people there are of each size, with the 5th, 50th and 95th percentiles."""
    X, Y = (lambda z: 340 + 105 * z), (lambda z: 250 - 190 * 2.718281828 ** (-z * z / 2))
    curve = lambda a, b: [(X(a + (b - a) * i / 60), Y(a + (b - a) * i / 60)) for i in range(61)]
    b = ''
    for lo, hi, fill in ((-3, -1.645, '#f1c9ae'), (-1.645, 1.645, LT), (1.645, 3, '#f1c9ae')):
        b += poly([(X(lo), 250), *curve(lo, hi), (X(hi), 250)], fill, 'none', 0)
    b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in curve(-3, 3))}" fill="none" stroke="{INK}" stroke-width="3"/>' + line(20, 250, 660, 250, INK, 2)
    for z, n, c, d in ((-1.645, '5th', 'Reaching', 'design for this end'), (0, '50th', 'Average', ''), (1.645, '95th', 'Fitting into', 'design for this end')):
        b += line(X(z), 250, X(z), Y(z), OR, 3) + text(X(z), 272, n, 18, fill=OR, weight='bold')
        b += text(X(z), 298, c, 17, weight='bold') + text(X(z), 319, d, 15)
    b += text(22, 272, 'smallest', 14, 'start', GR) + text(658, 272, 'largest', 14, 'end', GR) + text(262, 205, 'Most people', 16) + text(340, 30, 'How many people are this size?', 17, weight='bold')
    save('learn/percentiles', 680, 332, b)


if __name__ == '__main__':
    for draw in (checkpoints, creative_cycle, look_underneath, hierarchy, isometric, orthographic, kerf, extrude, layers,
                 double_diamond, gantt, circular, cad_cam, control, breadboard, circuits,
                 slicer_steps, supports, card_strength, caliper, cad_tools, laser_modes,
                 iterations, drawing_types, process_families, handles, break_even, futures, hand_sizes, sneaker_ip, journey, event_plan, risk_grid, material_words, percentiles):
        draw()
