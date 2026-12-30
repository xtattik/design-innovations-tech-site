"""Make the Creative Cycle project portfolio from tools/portfolio/creative-cycle.yaml.

    pip install -r requirements-dev.txt
    python tools/build_portfolio.py            every file
    python tools/build_portfolio.py pdf        only the PDFs (or docx, or pptx)

Each kind of file comes in a full version, with explanations and examples, and a short version, with only headings and questions.
The PDFs have ruled lines and drawing space. In the Word documents and slide decks, students type over the grey prompts.
Needs Chrome, Edge or Chromium. Set the environment variable CHROME if it isn't found.
"""
import html
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_folio  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs' / 'files' / 'portfolio'
CYCLE = ROOT / 'docs' / 'images' / 'start' / 'creative-cycle.svg'
CYCLE_ALT = ('The Creative Cycle. Consider leads to Combine, then Craft, then Critique, and back to Consider. '
             'Dashed arrows show that you can also go from Critique straight back to Combine or Craft.')
VERSIONS = {'full': 'Full version: with explanations and examples', 'short': 'Short version: headings and questions'}
GREY, DARK = '6B6B6B', '222222'
TYPE_HERE = 'Record your thoughts here. Expand as needed.'
DRAW_HERE = 'Add sketches, photos or diagrams here, with notes. Expand as needed.'


def load():
    return yaml.safe_load((ROOT / 'tools' / 'portfolio' / 'creative-cycle.yaml').read_text(encoding='utf-8'))


def tint(colour, amount=0.88):
    """The same colour, mixed with white."""
    rgb = [int(colour[i:i + 2], 16) for i in (0, 2, 4)]
    return ''.join(f'{round(c + (255 - c) * amount):02X}' for c in rgb)


def browser(*flags):
    exe = build_folio.find_browser()
    with tempfile.TemporaryDirectory() as tmp:
        extra = ['--no-sandbox'] if sys.platform == 'linux' else []
        subprocess.run([exe, '--headless', '--disable-gpu', f'--user-data-dir={tmp}', *extra, *flags], check=True, capture_output=True, timeout=120)


# ------------------------------------------------------------------ PDF
PAGES = """
const mm = document.querySelector('.sheet').offsetWidth / 210, end = 280.2
const free = s => end - Math.max(...[...s.children].filter(e => !e.matches('.foot')).map(e => e.offsetTop + e.offsetHeight)) / mm
const spaces = s => s.querySelectorAll(':scope > .b')
for (let s = document.querySelector('.sheet'); s; s = s.nextElementSibling) {
  const moved = []
  while (free(s) < 0 && spaces(s).length > (s.querySelector(':scope > .think') ? 0 : 1)) { const last = [...spaces(s)].pop(); moved.unshift(last); last.remove() }
  if (moved.length) {
    const next = s.cloneNode(false), title = s.querySelector('h2') || s.querySelector('h1'), h = document.createElement('h2')
    h.innerHTML = title.classList.contains('next') ? title.innerHTML : title.textContent.split(':')[0] + ' <small>(continued)</small>'
    h.className = 'next'
    next.append(s.querySelector('.top').cloneNode(true), h, ...moved, s.querySelector('.foot').cloneNode(true))
    s.after(next)
  }
  if (s.querySelector(':scope > .think') && ![...spaces(s)].some(b => b.dataset.grow === '1') && free(s) > 35)
    s.querySelector('.foot').insertAdjacentHTML('beforebegin', '<div class="b" data-grow="1" style="flex:1 0 auto"><div class="draws" style="flex:1 0 30mm"><div class="draw">My first thoughts, notes and sketches</div></div></div>')
}
// Fill the rest of a page with more writing lines.
for (const s of document.querySelectorAll('.sheet')) {
  const last = [...spaces(s)].pop()
  if (!last || free(s) < 12 || !last.querySelector('.lines')) continue
  last.style.flexGrow = 1
  for (const l of last.querySelectorAll('.lines')) { l.style.flex = '1 0 ' + l.offsetHeight + 'px'; l.style.height = 'auto' }
}
const all = [...document.querySelectorAll('.sheet')]
all.forEach((s, i) => { s.querySelector('.foot span:last-child').textContent = `Page ${i + 1} of ${all.length}` })
const bad = all.filter(s => free(s) < -0.5)
if (bad.length) document.body.innerHTML = '<h1>DOES NOT FIT: ' + bad.map(s => s.querySelector('h2, h1').textContent).join(', ') + '</h1>'
"""
CSS = """
.b { display: flex; flex-direction: column } .b > .grid:only-child { align-content: stretch } h2 small { font-weight: normal; font-size: 11pt }
@page { size: A4; margin: 0 }
* { box-sizing: border-box } body { margin: 0; font: 11pt/1.42 Arial, Helvetica, sans-serif; color: #222;
 -webkit-print-color-adjust: exact; print-color-adjust: exact }
.sheet { width: 210mm; height: 297mm; padding: 12mm 15mm 17mm; position: relative; display: flex; flex-direction: column; break-after: page; overflow: hidden }
.sheet:last-child { break-after: auto }
.sheet > * { flex: none }
.top { display: flex; justify-content: space-between; font-size: 9pt; color: #666; border-bottom: .6mm solid var(--c); padding-bottom: 1.5mm; margin-bottom: 4mm }
.top b { color: var(--c) }
.foot { position: absolute; bottom: 8mm; left: 15mm; right: 15mm; font-size: 9pt; color: #666; display: flex; justify-content: space-between }
.band { background: var(--c); color: #fff; border-radius: 2.5mm; padding: 4mm 6mm; margin-bottom: 4mm }
.band h1 { font-size: 24pt; margin: 0; line-height: 1.15 } .band p { margin: 1.5mm 0 0; font-size: 13pt } .band .sum { font-size: 10.5pt }
h1.title { font-size: 30pt; line-height: 1.15; margin: 6mm 0 2mm; color: #a8480f }
h2 { font-size: 16pt; color: var(--c); margin: 0 0 1.5mm; line-height: 1.2 } p + h2 { margin-top: 3mm } h3 { font-size: 11.5pt; margin: 3mm 0 1mm } p { margin: 0 0 2mm }
.think { background: var(--t); border-radius: 2mm; padding: 2.5mm 4mm; margin: 1.5mm 0 3mm } .think b { color: var(--c) }
.think ul { margin: 1mm 0 0; padding-left: 5mm } .think li { margin: .8mm 0 }
.eg { border-left: 1.2mm solid var(--c); padding: .5mm 0 .5mm 4mm; margin: 1mm 0 3mm; font-size: 10.5pt } .eg b { color: var(--c) }
.lab { font-weight: bold; margin: 1.5mm 0 0 }
.lines { position: relative; overflow: hidden; margin-bottom: 3mm } .lines i { display: block; height: 9mm; border-bottom: .25mm solid #b5b5b5 }
.lines div { position: absolute; inset: 0 }
.draws { display: grid; gap: 4mm; margin: 1.5mm 0 4mm } .draw { border: .3mm solid #aaa; border-radius: 2mm; padding: 1.8mm 3mm; font-size: 10pt; color: #444 }
.grid { display: grid; border: .3mm solid #999; border-width: .3mm 0 0 .3mm; margin: 1.5mm 0 4mm }
.grid > div { border: .3mm solid #999; border-width: 0 .3mm .3mm 0; padding: 1.5mm 2mm; font-size: 10pt }
.grid .h { background: var(--c); color: #fff; font-weight: bold } .grid .f { background: var(--t); font-weight: bold }
.fields div { display: flex; align-items: flex-end; height: 12mm; gap: 3mm; font-weight: bold } .fields i { flex: 1; border-bottom: .25mm solid #999 }
.cycle { display: block; width: 150mm; margin: 5mm auto }
.howto { margin: 1mm 0 3mm; padding-left: 5mm } .howto li { margin: 1.6mm 0 }
"""
esc = html.escape


def pdf_block(b):
    """One response space. The script in PAGES moves whole spaces to the next page when they don't fit."""
    grow = 1 if b.get('grow') else 0
    size = f'flex:{grow} 0 '
    if 'lines' in b:
        inner = f'<p class="lab">{esc(b["lines"])}</p><div class="lines" style="{size}{b["n"] * 9}mm"><div>' + '<i></i>' * 30 + '</div></div>'
    elif 'draw' in b or 'draws' in b:
        caps = b.get('draws') or [b['draw']]
        inner = (f'<div class="draws" style="{size}{b["mm"]}mm;grid-template-columns:repeat({len(caps)},1fr)">'
                 + ''.join(f'<div class="draw">{esc(c)}</div>' for c in caps) + '</div>')
    elif 'finish' in b:
        inner = ''.join(f'<p class="lab">{esc(s)}…</p><div class="lines" style="flex:none;height:{b["n"] * 9}mm"><div>' + '<i></i>' * 30 + '</div></div>'
                        for s in b['finish'])
    elif 'table' in b:
        heads, fill = b['table'], b.get('fill', [])
        cells = ''.join(f'<div class="h">{esc(h)}</div>' for h in heads)
        for r in range(b['rows']):
            cells += f'<div class="f">{esc(fill[r])}</div>' if fill else '<div></div>'
            cells += '<div></div>' * (len(heads) - 1)
        cols = ' '.join(f'{w}fr' for w in b['widths'])
        inner = f'<div class="grid" style="{size}auto;grid-template-columns:{cols};grid-template-rows:auto repeat({b["rows"]},minmax({b["mm"]}mm,1fr))">{cells}</div>'
    elif 'guide' in b:
        cells = ''.join(f'<div class="h">{esc(h)}</div>' for h in b['guide'])
        cells += ''.join(f'<div{" class=f" if i == 1 else ""}>{esc(c)}</div>' for row in b['rows'] for i, c in enumerate(row))
        inner = f'<div class="grid" style="grid-template-columns:4fr 2.4fr 4fr">{cells}</div>'
    elif 'ask' in b:
        inner = pdf_think(b['think'], b['ask'])
    else:
        raise ValueError(b)
    return f'<div class="b" data-grow="{grow}" style="{size}auto">{inner}</div>'


def pdf_think(questions, heading='Think about:'):
    return f'<div class="think"><b>{esc(heading)}</b><ul>' + ''.join(f'<li>{esc(q)}</li>' for q in questions) + '</ul></div>'


def paras(items):
    return ''.join(f'<p>{esc(p)}</p>' for p in items)


def pdf_sheets(data, full):
    """[(section name, colour, html)], one for each A4 page."""
    sheets = []
    fields = '<div class="fields">' + ''.join(f'<div>{f}<i></i></div>' for f in ('Project', 'Name', 'Dates')) + '</div>'
    svg = '<img class="cycle" src="' + CYCLE.as_uri() + '">'
    howto = '<ul class="howto">' + ''.join(f'<li>{esc(h)}</li>' for h in data['howto']) + '</ul>'
    if full:
        sheets.append(('Start here', 'A8480F', f'<h1 class="title">{esc(data["title"])}</h1>{fields}<h2 style="margin-top:9mm">How to use this portfolio</h2>{howto}'
                       f'<p class="eg"><b>For example:</b> {esc(data["example_note"])}</p>'))
        table = ''.join(f'<div class="f" style="color:#{s["colour"]}">{i}. {s["name"]}</div><div>{esc(s["summary"])}</div>' for i, s in enumerate(data['sections'], 1))
        sheets.append(('Start here', 'A8480F', f'<h2>The four parts of the cycle</h2>{svg}<div class="grid" style="grid-template-columns:1fr 3.4fr">{table}</div>{paras(data["cycle"]["why"])}'))
    else:
        sheets.append(('Start here', 'A8480F', f'<h1 class="title">{esc(data["title"])}</h1>{fields}{svg}<p>{esc(data["howto"][1])}</p><p>{esc(data["howto"][2])}</p>'))
    name, colour, first = sheets[0]
    sheets[0] = (name, colour, f'{first}<p style="margin-top:auto;font-size:9pt;color:#666">{esc(data["credit"])}</p>')
    for s in data['sections']:
        page = [f'<div class="band"><h1>{s["name"]}</h1><p>{esc(s["question"])}</p><p class="sum">{esc(s["sum"])}</p></div>']
        if full:
            page.append(paras(s['why']))
        for i, part in enumerate(s['parts']):
            if i:
                page = []
            page.append(f'<h2>{esc(part["name"])}</h2>')
            if full:
                page.append(paras(part['why']))
            page.append(pdf_think(part['think']))
            if full:
                page.append(f'<p class="eg"><b>For example:</b> {esc(part["example"])}</p>')
            for b in part['do']:
                if 'page' in b:
                    sheets.append((s['name'], s['colour'], ''.join(page)))
                    page = [f'<h2 class="next">{esc(part["name"].split(":")[0])} <small>(continued)</small></h2>']
                    continue
                page.append(pdf_block(b))
            sheets.append((s['name'], s['colour'], ''.join(page)))
    r = data['reflection']
    sheets.append((r['name'], r['colour'], f'<div class="band"><h1>{r["name"]}</h1></div>' + (paras(r['why']) if full else '') + pdf_think(r['think'])
                   + ''.join(pdf_block(b) for b in r['do'])))
    return sheets


def pdf_html(data, full):
    sheets = pdf_sheets(data, full)
    body = ''.join(
        f'<section class="sheet" style="--c:#{c};--t:#{tint(c)}"><div class="top"><span>{esc(data["short"])}</span><b>{name}</b></div>{inner}'
        f'<div class="foot"><span>Need more room? Add another page.</span><span></span></div></section>'
        for name, c, inner in sheets)
    return f'<!doctype html><html lang="en-AU"><meta charset="utf-8"><title>{esc(data["title"])}</title><style>{CSS}</style>{body}<script>{PAGES}</script></html>'


def build_pdf(data, version, path):
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / 'portfolio.html'
        page.write_text(pdf_html(data, version == 'full'), encoding='utf-8')
        browser('--no-pdf-header-footer', '--allow-file-access-from-files', f'--print-to-pdf={path}', page.as_uri())


# ------------------------------------------------------------------ Word
def cycle_png(folder):
    png = Path(folder) / 'cycle.png'
    w, h = 830, 465
    page = Path(folder) / 'cycle.html'
    page.write_text(f'<style>body{{margin:0}}</style>{CYCLE.read_text(encoding="utf-8")}', encoding='utf-8')
    browser(f'--screenshot={png}', f'--window-size={w},{h}', '--force-device-scale-factor=2', '--hide-scrollbars', page.as_uri())
    return png


def build_docx(data, version, path):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Cm, Pt, RGBColor

    full = version == 'full'
    doc = Document()
    page = doc.sections[0]
    page.page_width, page.page_height = Cm(21), Cm(29.7)
    page.left_margin = page.right_margin = Cm(2)
    page.top_margin = page.bottom_margin = Cm(1.8)
    core = doc.core_properties
    core.title, core.author, core.comments, core.language = data['title'], '', VERSIONS[version], 'en-AU'
    core.created = core.modified = datetime(2026, 12, 30)

    for name, size, before, after in (('Normal', 11, 0, 6), ('Title', 26, 0, 6), ('Heading 1', 22, 0, 4), ('Heading 2', 15, 18, 4), ('Heading 3', 11.5, 10, 2),
                                      ('List Bullet', 11, 0, 2)):
        st = doc.styles[name]
        st.font.name, st.font.size = 'Arial', Pt(size)
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in [a for a in fonts.attrib if 'Theme' in a]:
            del fonts.attrib[a]
        for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
            fonts.set(qn(a), 'Arial')
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(before), Pt(after)
        if name != 'Normal':
            st.font.color.rgb = RGBColor.from_string(DARK)
    lang = OxmlElement('w:lang')
    lang.set(qn('w:val'), 'en-AU')
    rpr = doc.styles['Normal'].element.get_or_add_rPr()
    rpr.append(lang)
    border = doc.styles['Title'].element.pPr.find(qn('w:pBdr'))
    if border is not None:
        doc.styles['Title'].element.pPr.remove(border)

    def shade(par, fill, bar=None):
        ppr = par._p.get_or_add_pPr()
        if bar:
            ppr.insert_element_before(parse_xml(f'<w:pBdr {nsdecls("w")}><w:left w:val="single" w:sz="24" w:space="6" w:color="{bar}"/></w:pBdr>'),
                                      'w:shd', 'w:tabs', 'w:spacing', 'w:ind', 'w:jc', 'w:rPr')
        if fill:
            ppr.insert_element_before(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>'), 'w:tabs', 'w:spacing', 'w:ind', 'w:jc', 'w:rPr')

    def heading(text, level, colour):
        h = doc.add_heading(text, level)
        for r in h.runs:
            r.font.color.rgb = RGBColor.from_string(colour)
        return h

    def write(parent, prompt):
        """A grey prompt that disappears when a student types in it (in Word). In other programs, it's text to type over."""
        style = 'w:val="Normal"'
        parent.append(parse_xml(
            f'<w:sdt {nsdecls("w")}><w:sdtPr><w:alias w:val="Your answer"/><w:showingPlcHdr/></w:sdtPr><w:sdtContent><w:p><w:pPr><w:pStyle {style}/>'
            f'<w:spacing w:before="40" w:after="160"/></w:pPr><w:r><w:rPr><w:i/><w:color w:val="{GREY}"/></w:rPr><w:t>{esc(prompt)}</w:t></w:r></w:p></w:sdtContent></w:sdt>'))

    body = doc.element.body

    def answer(label, prompt=TYPE_HERE):
        doc.add_heading(label, 3)
        write(body, prompt)
        body.append(body.sectPr)  # keep the page settings last

    def questions(items, title='Think about:'):
        p = doc.add_paragraph()
        p.add_run(title).bold = True
        p.paragraph_format.space_after, p.paragraph_format.keep_with_next = Pt(2), True
        for q in items:
            doc.add_paragraph(q, 'List Bullet')

    def example(text, colour):
        p = doc.add_paragraph()
        shade(p, tint(colour), colour)
        p.paragraph_format.left_indent, p.paragraph_format.space_before = Cm(0.4), Pt(8)
        p.add_run('For example: ').bold = True
        p.add_run(text)

    def cell_fill(cell, fill):
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>'))

    def table(heads, rows, widths, colour, first=False):
        t = doc.add_table(rows=1, cols=len(heads), style='Table Grid')
        t.autofit = False
        total = 17 / sum(widths)
        for i, h in enumerate(heads):
            c = t.rows[0].cells[i]
            cell_fill(c, colour)
            r = c.paragraphs[0].add_run(h)
            r.bold, r.font.color.rgb = True, RGBColor(255, 255, 255)
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                r = cells[i].paragraphs[0].add_run(v)
                if first and i == 0:
                    r.bold = True
                    cell_fill(cells[i], tint(colour))
        for row in t.rows:
            row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            for i, c in enumerate(row.cells):
                c.width = Cm(widths[i] * total)
                c.paragraphs[0].paragraph_format.space_before = c.paragraphs[0].paragraph_format.space_after = Pt(4)
        for i, col in enumerate(t.columns):
            col.width = Cm(widths[i] * total)

    def block(b, colour):
        if 'page' in b:
            return
        if 'lines' in b:
            answer(b['lines'])
        elif 'draw' in b or 'draws' in b:
            for c in b.get('draws') or [b['draw']]:
                answer(c, DRAW_HERE)
        elif 'finish' in b:
            for s in b['finish']:
                answer(f'{s}…')
        elif 'ask' in b:
            questions(b['think'], b['ask'])
        elif 'guide' in b:
            table(b['guide'], b['rows'], [38, 24, 38], colour)
        else:
            fill = b.get('fill')
            rows = [[f] + [''] * (len(b['table']) - 1) for f in fill] if fill else [[''] * len(b['table'])] * 3
            table(b['table'], rows, b['widths'], colour, bool(fill))
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            r = p.add_run('Add rows as you need them. Press Tab in the last box.')
            r.italic, r.font.size, r.font.color.rgb = True, Pt(9.5), RGBColor.from_string(GREY)

    title = doc.add_paragraph(data['title'], 'Title')
    title.runs[0].font.color.rgb = RGBColor.from_string('A8480F')
    for f in ('Project', 'Name', 'Dates'):
        doc.add_paragraph().add_run(f'{f}: ').bold = True
    if full:
        heading('How to use this portfolio', 2, 'A8480F')
        for h in data['howto'][:4]:
            doc.add_paragraph(h, 'List Bullet')
        doc.add_paragraph('Your teacher will tell you what your project has to include. The spaces grow as you type, and you can delete any that you don\'t need.', 'List Bullet')
        example(data['example_note'], 'A8480F')
    else:
        doc.add_paragraph(data['howto'][1])
        doc.add_paragraph(data['howto'][2])
    heading('The four parts of the cycle', 2, 'A8480F')
    with tempfile.TemporaryDirectory() as tmp:
        pic = doc.add_paragraph()
        pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pic.add_run().add_picture(str(cycle_png(tmp)), width=Cm(11.5))
        pic._p.xpath('.//wp:docPr')[0].set('descr', CYCLE_ALT)
    if full:
        for i, s in enumerate(data['sections'], 1):
            p = doc.add_paragraph()
            r = p.add_run(f'{i}. {s["name"]}: ')
            r.bold, r.font.color.rgb = True, RGBColor.from_string(s['colour'])
            p.add_run(s['summary'])
        for w in data['cycle']['why']:
            doc.add_paragraph(w)

    def section(s, parts):
        h = heading(s['name'], 1, 'FFFFFF')
        h.paragraph_format.page_break_before = True
        shade(h, s['colour'])
        if 'question' in s:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            r = p.add_run(s['question'])
            r.bold, r.font.size = True, Pt(13)
            doc.add_paragraph(s['sum'])
        if full:
            for w in s['why']:
                doc.add_paragraph(w)
        for part in parts:
            if 'name' in part:
                heading(part['name'], 2, s['colour'])
                if full:
                    for w in part['why']:
                        doc.add_paragraph(w)
            questions(part['think'])
            if full and 'example' in part:
                example(part['example'], s['colour'])
            for b in part['do']:
                block(b, s['colour'])

    for s in data['sections']:
        section(s, s['parts'])
    r = data['reflection']
    section({k: r[k] for k in ('name', 'colour', 'why')}, [{'think': r['think'], 'do': r['do']}])

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(24)
    c = p.add_run(data['credit'])
    c.font.size, c.font.color.rgb = Pt(9), RGBColor.from_string(GREY)

    foot = page.footer.paragraphs[0]
    foot.add_run(f'{data["short"]}   |   Page ')
    foot._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"><w:r><w:t>1</w:t></w:r></w:fldSimple>'))
    for run in foot.runs:
        run.font.size, run.font.color.rgb = Pt(9), RGBColor.from_string(GREY)
    doc.save(path)


# ------------------------------------------------------------------ slides
def build_pptx(data, version, path):
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.dml import MSO_LINE
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
    from pptx.oxml.ns import qn
    from pptx.util import Inches, Pt

    full = version == 'full'
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    core = prs.core_properties
    core.title, core.author, core.last_modified_by, core.comments, core.language = data['title'], '', '', VERSIONS[version], 'en-AU'
    core.created = core.modified = datetime(2026, 12, 30)
    rgb = RGBColor.from_string
    LEFT, WIDE, TOP = 0.6, 12.13, 1.45

    def place(shape, x, y, w, h):
        shape.left, shape.top, shape.width, shape.height = Inches(x), Inches(y), Inches(w), Inches(h)

    # Arial everywhere, so the slides look the same in PowerPoint, Google Slides and Canva.
    master = prs.slide_master
    theme = next(r.target_part for r in master.part.rels.values() if r.reltype.endswith('/theme'))
    theme._blob = theme.blob.replace(b'<a:latin typeface="Calibri"/>', b'<a:latin typeface="Arial"/>')
    for level in master.element.find(qn('p:txStyles')).find(qn('p:bodyStyle')):
        for tag in ('a:buChar', 'a:buFont'):
            for el in level.findall(qn(tag)):
                level.remove(el)
        level.set('marL', '0')
        level.set('indent', '0')
        rpr = level.find(qn('a:defRPr'))
        if rpr is not None:
            level.insert(list(level).index(rpr), level.makeelement(qn('a:buNone'), {}))
            rpr.set('sz', '1600')
    title_style = master.element.find(qn('p:txStyles')).find(qn('p:titleStyle')).find(qn('a:lvl1pPr'))
    title_style.set('algn', 'l')
    title_style.find(qn('a:defRPr')).set('sz', '2800')
    title_style.find(qn('a:defRPr')).set('b', '1')
    layouts = {'title': prs.slide_layouts[5], 'one': prs.slide_layouts[1], 'two': prs.slide_layouts[3]}
    for shape in [*master.placeholders, *(p for lay in layouts.values() for p in lay.placeholders)]:
        if shape.placeholder_format.type in (1, 3):
            place(shape, LEFT, 0.45, WIDE, 0.85)
        elif shape.placeholder_format.idx in (10, 11, 12):
            shape._element.getparent().remove(shape._element)
        else:
            place(shape, LEFT, TOP, WIDE, 5.5)
    keep = {id(lay._element) for lay in layouts.values()}
    for lay in list(prs.slide_layouts):
        if id(lay._element) not in keep:
            prs.slide_layouts.remove(lay)

    def fit(frame, margin=0.08):
        frame.word_wrap, frame.auto_size = True, MSO_AUTO_SIZE.NONE
        frame.margin_left = frame.margin_right = Inches(margin)
        frame.margin_top = frame.margin_bottom = Inches(0.05)

    def bar(slide, colour):
        s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.22))
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(colour)
        s.line.fill.background()

    def new(kind, title, colour):
        slide = prs.slides.add_slide(layouts[kind])
        bar(slide, colour)
        slide.shapes.title.text = title
        fit(slide.shapes.title.text_frame)
        slide.shapes.title.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        slide.shapes.title.text_frame.paragraphs[0].runs[0].font.color.rgb = rgb(colour)
        return slide

    def textbox(slide, x, y, w, h, paragraphs, size=16, fill=None, gap=8, bullets=False, anchor=None):
        """paragraphs: each one is a string, or a list of (text, bold, colour)."""
        box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        fit(box.text_frame, 0.2 if fill else 0.08)
        if fill:
            box.fill.solid()
            box.fill.fore_color.rgb = rgb(fill)
            box.text_frame.margin_top = Inches(0.14)
        if anchor:
            box.text_frame.vertical_anchor = anchor
        for i, runs in enumerate(paragraphs):
            p = box.text_frame.paragraphs[0] if i == 0 else box.text_frame.add_paragraph()
            p.space_after = Pt(gap)
            plain = isinstance(runs, str)
            if bullets and plain:
                ppr = p._p.get_or_add_pPr()
                ppr.set('marL', '228600')
                ppr.set('indent', '-228600')
                ppr.append(ppr.makeelement(qn('a:buFont'), {'typeface': 'Arial'}))
                ppr.append(ppr.makeelement(qn('a:buChar'), {'char': '•'}))
            for text, bold, colour in ([(runs, False, DARK)] if plain else runs):
                r = p.add_run()
                r.text, r.font.size, r.font.bold, r.font.color.rgb = text, Pt(size), bold, rgb(colour)
        return box

    def prompt(slide, idx, x, y, w, h, colour, text='Type your thoughts here'):
        ph = slide.placeholders[idx]
        place(ph, x, y, w, h)
        fit(ph.text_frame, 0.15)
        ph.text_frame.text = text
        r = ph.text_frame.paragraphs[0].runs[0]
        r.font.size, r.font.color.rgb = Pt(16), rgb(GREY)
        ph.line.color.rgb, ph.line.width = rgb(tint(colour, 0.5)), Pt(1)

    def label(slide, x, y, w, text, colour):
        textbox(slide, x, y, w, 0.65, [[(text, True, colour)]], 15, anchor=MSO_ANCHOR.BOTTOM)

    def picture_space(slide, x, y, w, h, colour):
        s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        s.fill.solid()
        s.fill.fore_color.rgb = rgb('FFFFFF')
        s.line.color.rgb, s.line.width, s.line.dash_style = rgb(colour), Pt(1.5), MSO_LINE.DASH
        s.shadow.inherit = False
        s.name = 'Picture space'
        fit(s.text_frame)
        s.text_frame.text = 'Add a photo, sketch, screenshot or video here. Then delete this box.'
        r = s.text_frame.paragraphs[0].runs[0]
        r.font.size, r.font.color.rgb = Pt(14), rgb(GREY)

    def table(slide, heads, rows, widths, colour, y, h, first=False, size=14, x=LEFT, wide=WIDE):
        t = slide.shapes.add_table(len(rows) + 1, len(heads), Inches(x), Inches(y), Inches(wide), Inches(h)).table
        for i, w in enumerate(widths):
            t.columns[i].width = Inches(wide * w / sum(widths))
        t.rows[0].height = Inches(0.45)
        for r in list(t.rows)[1:]:
            r.height = Inches((h - 0.45) / len(rows))
        for ri, row in enumerate([heads, *rows]):
            for ci, v in enumerate(row):
                c = t.cell(ri, ci)
                c.fill.solid()
                c.fill.fore_color.rgb = rgb(colour if ri == 0 else tint(colour) if first and ci == 0 else 'FFFFFF' if ri % 2 else 'F6F6F6')
                c.text = v
                p = c.text_frame.paragraphs[0]
                p.font.size, p.font.bold, p.font.color.rgb = Pt(size), ri == 0 or (first and ci == 0), rgb('FFFFFF' if ri == 0 else DARK)

    def asked(slide, items, colour, heading='Think about:', w=4.4):
        textbox(slide, LEFT, TOP, w, 5.5, [[(heading, True, colour)], *items], 16, tint(colour), 9, bullets=True)

    def work(part, colour, name):
        """One slide with the questions and the first space, then slides for the other spaces."""
        queue = [b for b in part['do'] if 'page' not in b]
        half = (WIDE - 0.4) / 2

        def grid(s, b, x, wide, size):
            if 'finish' in b:
                table(s, ['Finish the sentence', 'My answer'], [[f'{f}…', ''] for f in b['finish']], [38, 62], colour, TOP, 5.4, True, size, x, wide)
            elif 'guide' in b:
                table(s, b['guide'], b['rows'], [38, 24, 38], colour, TOP, 5.0, False, size, x, wide)
            else:
                fill = b.get('fill')
                rows = [[f] + [''] * (len(b['table']) - 1) for f in fill] if fill else [[''] * len(b['table'])] * 5
                table(s, b['table'], rows, b['widths'], colour, TOP, 5.4, bool(fill), size, x, wide)

        def pictures(s, captions, x, wide):
            w = (wide - 0.4) / 2
            for k, c in enumerate(captions):
                left = x + k * (w + 0.4)
                label(s, left, TOP - 0.15, w, c, colour)
                picture_space(s, left, TOP + 0.6, w, 3.3, colour)
                prompt(s, k + 1, left, TOP + 4.1, w, 1.4, colour, 'Type your notes here')

        def questions_first(think, heading, b):
            x, w = LEFT + 4.7, WIDE - 4.7
            s = new('one' if 'lines' in b or 'draw' in b else 'two' if 'draws' in b else 'title', name, colour)
            asked(s, think, colour, heading)
            if 'lines' in b:
                label(s, x, TOP - 0.15, w, b['lines'], colour)
                prompt(s, 1, x, TOP + 0.55, w, 4.95, colour)
            elif 'draw' in b:
                label(s, x, TOP - 0.15, w, b['draw'], colour)
                picture_space(s, x, TOP + 0.6, w, 3.3, colour)
                prompt(s, 1, x, TOP + 4.1, w, 1.4, colour, 'Type your notes here')
            elif 'draws' in b:
                pictures(s, b['draws'], x, w)
            else:
                grid(s, b, x, w, 12)

        questions_first(part['think'], 'Think about:', queue.pop(0))
        while queue:
            b = queue.pop(0)
            after = queue[0] if queue else {}
            if 'ask' in b:
                questions_first(b['think'], b['ask'], queue.pop(0))
            elif 'lines' in b:
                pair = [b, queue.pop(0)] if 'lines' in after else [b]
                s = new('two' if len(pair) == 2 else 'one', name, colour)
                for k, one in enumerate(pair):
                    x, w = LEFT + k * (half + 0.4), half if len(pair) == 2 else WIDE
                    label(s, x, TOP - 0.15, w, one['lines'], colour)
                    prompt(s, k + 1, x, TOP + 0.55, w, 4.95, colour)
            elif 'draw' in b:
                s = new('title' if 'finish' in after else 'one', name, colour)
                label(s, LEFT, TOP - 0.15, half, b['draw'], colour)
                picture_space(s, LEFT, TOP + 0.6, half, 4.9, colour)
                x = LEFT + half + 0.4
                if 'finish' in after:
                    grid(s, queue.pop(0), x, half, 14)
                elif 'lines' in after:
                    label(s, x, TOP - 0.15, half, queue.pop(0)['lines'], colour)
                    prompt(s, 1, x, TOP + 0.6, half, 4.9, colour)
                else:
                    prompt(s, 1, x, TOP + 0.6, half, 4.9, colour, 'Type your notes here')
            elif 'draws' in b:
                pictures(new('two', name, colour), b['draws'], LEFT, WIDE)
            else:
                grid(new('title', name, colour), b, LEFT, WIDE, 16)

    def opener(name, question, line, colour):
        s = prs.slides.add_slide(layouts['title'])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(colour)
        place(s.shapes.title, 1, 2.1, 11.3, 1.3)
        s.shapes.title.text = name
        r = s.shapes.title.text_frame.paragraphs[0].runs[0]
        r.font.size, r.font.color.rgb = Pt(54), rgb('FFFFFF')
        fit(s.shapes.title.text_frame)
        if question:
            textbox(s, 1, 3.5, 11.3, 1.8, [[(question, False, 'FFFFFF')], [(line, False, 'FFFFFF')]], 24, gap=12)

    orange = 'A8480F'
    s = new('one', data['title'], orange)
    place(s.shapes.title, 1, 1.7, 11.3, 1.1)
    s.shapes.title.text_frame.paragraphs[0].runs[0].font.size = Pt(40)
    prompt(s, 1, 1, 3.2, 8.5, 2.2, orange, 'Project:')
    for t in ('Name:', 'Dates:'):
        p = s.placeholders[1].text_frame.add_paragraph()
        r = p.add_run()
        r.text = t
    for p in s.placeholders[1].text_frame.paragraphs:
        p.space_after = Pt(12)
        p.runs[0].font.size, p.runs[0].font.color.rgb = Pt(22), rgb(DARK)
    textbox(s, 1, 6.5, 11.3, 0.6, [[(data['credit'], False, GREY)]], 11)
    with tempfile.TemporaryDirectory() as tmp:
        png = cycle_png(tmp)
        if full:
            s = new('title', 'How to use these slides', orange)
            tips = [*data['howto'][:4], "Your teacher will tell you what your project has to include. Copy any slide that you need more of, and delete the ones that you don't need."]
            textbox(s, LEFT, TOP, WIDE, 4.2, tips, 18, gap=12, bullets=True)
            textbox(s, LEFT, 5.75, WIDE, 0.9, [[('For example: ', True, orange), (data['example_note'], False, DARK)]], 16, tint(orange))
        s = new('title', 'The four parts of the cycle', orange)
        pic = s.shapes.add_picture(str(png), Inches(LEFT if full else 2.0), Inches(TOP), width=Inches(7.2 if full else 9.3))
        pic._element.nvPicPr.cNvPr.set('descr', CYCLE_ALT)
        if full:
            textbox(s, 8.1, TOP, 4.63, 5.6, data['cycle']['why'], 16, gap=12)
    for sec in data['sections']:
        c = sec['colour']
        opener(sec['name'], sec['question'], sec['sum'], c)
        if full:
            textbox(new('title', f'About {sec["name"]}', c), LEFT, TOP, 11.3, 5.4, sec['why'], 20, gap=16)
        for part in sec['parts']:
            if full:
                s = new('title', part['name'], c)
                textbox(s, LEFT, TOP, 7.4, 5.5, part['why'], 18, gap=14)
                textbox(s, LEFT + 7.8, TOP, WIDE - 7.8, 4.6, [[('For example', True, c)], part['example']], 17, tint(c), 10)
            work(part, c, part['name'])
    r = data['reflection']
    opener(r['name'], None, None, r['colour'])
    if full:
        textbox(new('title', f'About {r["name"].lower()}', r['colour']), LEFT, TOP, 11.3, 5.4, r['why'], 20)
    work(r, r['colour'], r['name'])
    prs.save(path)


BUILD = {'pdf': build_pdf, 'docx': build_docx, 'pptx': build_pptx}


def main(kinds):
    data = load()
    OUT.mkdir(parents=True, exist_ok=True)
    for kind in kinds or BUILD:
        for version in VERSIONS:
            path = OUT / f'creative-cycle-{version}.{kind}'
            BUILD[kind](data, version, path)
            print(f'wrote {path.relative_to(ROOT)}')


if __name__ == '__main__':
    if set(sys.argv[1:]) - set(BUILD):
        sys.exit(__doc__)
    main(sys.argv[1:])
