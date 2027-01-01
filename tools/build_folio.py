"""Print a student folio or a single sheet.

    python tools/build_folio.py project-1        tools/folio/project-1.md -> docs/files/project-1-folio.pdf
    python tools/build_folio.py team-kick-off    tools/sheets/team-kick-off.md -> docs/files/team-kick-off.pdf

Needs Chrome, Edge or Chromium. Set the environment variable CHROME if it isn't found.
Markdown, plus:  {4} = ruled lines   {box 60: caption} = drawing space   {boxes 60: one | two} = side by side
                 {page} = new page   {rows 9} = row height in mm for the next table
                 {rows 9: 30 70} = the same, with column widths in per cent
                 {matrix 27} = a question table with five choices, rows 27 mm high, and space to write in each box
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
PLACES = [r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
          '/opt/pw-browsers/chromium', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
CSS = """
@page { size: A4; margin: 14mm 15mm 16mm; @bottom-right { content: "Page " counter(page); font: 9pt Arial; color: #666 } }
* { box-sizing: border-box } body { font: 11pt/1.4 Arial, Helvetica, sans-serif; color: #222; margin: 0;
 -webkit-print-color-adjust: exact; print-color-adjust: exact }
h1 { font-size: 21pt; color: #a8480f; margin: 0 0 3mm } p { margin: 2mm 0 }
h2 { background: #a8480f; color: #fff; font-size: 14pt; padding: 2.2mm 4mm; border-radius: 2mm; margin: 0 0 3mm; break-after: avoid }
h3 { font-size: 12pt; color: #6e2d07; margin: 5mm 0 1mm; break-after: avoid }
blockquote { margin: 3mm 0; padding: 2mm 4mm; background: #fbe6d8; border-left: 1.2mm solid #a8480f; break-inside: avoid }
table { border-collapse: collapse; width: calc(100% - 1mm); margin: 2mm 0.5mm; break-inside: avoid } th { background: #fbe6d8; text-align: left }
td, th { border: .3mm solid #999; padding: 1.4mm 2mm; vertical-align: top } td { height: var(--row, 9mm) }
.ln { height: 8.5mm; border-bottom: .25mm solid #999 } .lines { margin-bottom: 3mm; break-inside: avoid }
.boxes { display: grid; gap: 3mm; margin: 2mm 0; break-inside: avoid }
.box { border: .35mm solid #888; border-radius: 1.5mm; padding: 1.2mm 2mm; font-size: 9.5pt; color: #555 }
.matrix td { font-size: 9.5pt; line-height: 1.25 } .matrix th { font-size: 9.5pt; border-width: .3mm 0; background: #fbe6d8 }
.matrix td:nth-child(2), .matrix td:nth-child(3) { background: #f6f6f6 } .matrix td:nth-child(5), .matrix td:nth-child(6) { background: #fdf4ee }
thead:not(:has(th:not(:empty))) { display: none }
.sheet .boxes { margin-right: .5mm } .sheet h2:not(:first-child) { margin-top: 5mm } .sheet .page + h2 { margin-top: 0 !important }
small { font-size: 8.5pt; color: #555 }
.page { break-before: page } ul { list-style: none; padding: 0; margin: 2mm 0 } li { margin: 1.2mm 0 }
"""


def directive(line):
    s = line.strip()
    if m := re.fullmatch(r'\{(\d+)\}', s):
        return '<div class="lines">' + '<div class="ln"></div>' * int(m[1]) + '</div>'
    if m := re.fullmatch(r'\{box(?:es)? (\d+): (.*)\}', s):
        caps = m[2].split('|')
        cols = len(caps) if len(caps) < 4 else 3 if len(caps) % 3 == 0 else 2
        return (f'<div class="boxes" style="grid-template-columns:repeat({cols},1fr)">'
                + ''.join(f'<div class="box" style="height:{m[1]}mm">{c.strip()}</div>' for c in caps) + '</div>')
    if s == '{page}':
        return '<div class="page"></div>'
    if m := re.fullmatch(r'\{matrix (\d+)\}', s):
        return f'<div class="rows matrix" data-row="{m[1]}"></div><colgroup>' + ''.join(f'<col style="width:{w}%">' for w in (20, 16, 16, 16, 16, 16)) + '</colgroup>'
    if m := re.fullmatch(r'\{rows (\d+)(?:: ([\d ]+))?\}', s):
        cols = ''.join(f'<col style="width:{w}%">' for w in (m[2] or '').split())
        return f'<div class="rows" data-row="{m[1]}"></div><colgroup>{cols}</colgroup>'


def render(text):
    out, chunk = [], []
    for line in text.split('\n') + [None]:
        d = None if line is None else directive(line)
        if line is not None and d is None:
            chunk.append(line)
            continue
        out.append(markdown.markdown('\n'.join(chunk), extensions=['tables', 'sane_lists']))
        chunk = []
        out.append(d or '')
    body = '\n'.join(out)
    return re.sub(r'<div class="(rows[ a-z]*)" data-row="(\d+)"></div>(<colgroup>.*?</colgroup>)\s*<table>', r'<table class="\1" style="--row:\2mm">\3', body)


def find_browser():
    browser = os.environ.get('CHROME') or next((p for p in PLACES if Path(p).exists()), None) or shutil.which('chromium') or shutil.which('google-chrome')
    if not browser:
        sys.exit('No browser found. Set CHROME to the path of Chrome or Edge.')
    return browser


def main(name):
    browser = find_browser()
    sheet = ROOT / 'tools' / 'sheets' / f'{name}.md'
    source = sheet if sheet.exists() else ROOT / 'tools' / 'folio' / f'{name}.md'
    title = name if sheet.exists() else f'{name}-folio'
    body = render(source.read_text(encoding='utf-8'))
    pdf = ROOT / 'docs' / 'files' / f'{title}.pdf'
    pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / 'folio.html'
        page.write_text(f'<!doctype html><html lang="en-AU"><meta charset="utf-8"><title>{title.replace('-', ' ').capitalize()}</title><style>{CSS}</style><body class="{'sheet' if sheet.exists() else 'folio'}">{body}</body></html>', encoding='utf-8')
        flags = ['--headless', '--disable-gpu', '--no-pdf-header-footer', f'--user-data-dir={tmp}/profile', f'--print-to-pdf={pdf}']
        if sys.platform == 'linux':
            flags.append('--no-sandbox')
        subprocess.run([browser, *flags, page.as_uri()], check=True, capture_output=True, timeout=120)
    if not pdf.exists():
        sys.exit('The browser did not make a PDF.')
    print(f'wrote {pdf}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
