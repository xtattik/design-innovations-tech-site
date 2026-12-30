"""Write teacher/coverage.md, and the "Syllabus mapping" box on each student page, from teacher/coverage.yaml.

    python tools/build_coverage.py
"""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TEACHER, DOCS = ROOT / 'teacher', ROOT / 'docs'
SYLLABUS = 'https://curriculum.nsw.edu.au/learning-areas/tas/design-innovation-technology-7-10-2025/overview'
START, END = '<!-- syllabus-box: made by tools/build_coverage.py -->', '<!-- /syllabus-box -->'

# NESA's headings, by the start of each point's code. The codes are ours, because the syllabus doesn't number its points.
HEADINGS = {
    'de': 'Design', 'dp': 'Designers and their practices', 'ie': 'Design innovation, inclusion and entrepreneurship',
    'inv': 'Investigation', 'idg': 'Idea generation and development', 'pr': 'Production and realisation', 'ev': 'Evaluation',
    'ut': 'Understanding technology', 'at': 'Applying technology',
}
# The rubric titles that each project page lists, and their outcomes.
RUBRICS = {
    'End users': 'DIT5-USR-01', 'Technical and practical skills': 'DIT5-DEP-01', 'Communication': 'DIT5-COM-01',
    'Risk management and safe work': 'DIT5-SAF-01', 'Tools, equipment and processes': 'DIT5-USE-01',
    'Developing and evaluating solutions': 'DIT5-EVL-01', 'Current and emerging technologies': 'DIT5-IVT-01', 'Materials': 'DIT5-MAT-01',
    'Designers and design practice': 'DIT5-WOR-01', 'Responsibilities, ethics and sustainability': 'DIT5-WOR-01',
    'Innovation and enterprise': 'DIT5-WOR-01',
}


def load():
    return yaml.safe_load((TEACHER / 'coverage.yaml').read_text(encoding='utf-8'))


def capital(s):
    return s[0].upper() + s[1:]


def render():
    topics = load()['topics']
    total = sum(len(t['points']) for t in topics)
    done = sum(len(t['points']) for t in topics if t.get('page'))
    out = ['# Coverage', '', '<!-- Made by tools/build_coverage.py from coverage.yaml. Edit that file, not this one. -->', '',
           f'The Stage 5 syllabus has {total} content points. Each one has one home topic. '
           f'**{done} of {total} are in topics that have a page so far.**', '',
           'The labels here are short summaries. For the exact wording, use the NESA syllabus.', '',
           '| Topic | Page | Content points |', '| --- | --- | --- |']
    for i, t in enumerate(topics, 1):
        page = f"[Written](../docs/learn/{t['page']})" if t.get('page') else 'Not yet'
        out.append(f"| {i}. {t['name']} | {page} | " + '; '.join(f'{label} ({code})' for code, label in t['points'].items()) + ' |')
    return '\n'.join(out) + '\n'


def box(rows, head, intro=''):
    note = f'These are short summaries, not the official wording. Check the [NESA syllabus]({SYLLABUS}) when you write a program.'
    body = [intro, ''] if intro else []
    body += ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join(['---'] * len(head)) + ' |']
    body += ['| ' + ' | '.join(r) + ' |' for r in rows] + ['', note]
    return '\n'.join([START, '??? note "Syllabus mapping"'] + ['    ' + b if b else '' for b in body] + [END])


def without_box(text):
    return re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n\n', '', text, flags=re.S)


def boxes():
    """The box for every page that has one, by path inside docs/."""
    data = load()
    outcome = {p: o for o, points in data['outcomes'].items() for p in points}
    label = {p: capital(n) for t in data['topics'] for p, n in t['points'].items()}
    pages = {f"learn/{t['page']}": list(t['points']) for t in data['topics']} | data['practice']
    head = ['Syllabus heading', 'Content on this page', 'Outcome']
    out = {}
    for page, points in pages.items():
        points = sorted(points, key=lambda p: (list(HEADINGS).index(p.split('-')[0]), p))
        out[page] = box([(HEADINGS[p.split('-')[0]], label[p], outcome[p]) for p in points], head)
    for f in sorted((DOCS / 'projects').glob('project-*.md')):
        text = without_box(f.read_text(encoding='utf-8'))
        listed = re.findall(r'^- (.+)$', text.split("## Show what you've learned")[1], re.M)
        assessed = list(data['outcomes']) if 'every' in text.split("## Show what you've learned")[1] else \
            [o for o in data['outcomes'] if o in {RUBRICS[r] for r in listed}]
        rows = [(f"[{t['name']}](../learn/{t['page']})", '; '.join(label[p] for p in t['points']),
                 ', '.join(sorted({outcome[p] for p in t['points']}))) for t in data['topics'] if f"../learn/{t['page']}" in text]
        intro = f"**Outcomes that the rubrics for this project cover:** {', '.join(assessed)}"
        out[f'projects/{f.name}'] = box(rows, ['Topic linked from this page', 'Content points', 'Outcomes'], intro)
    return out


def with_box(text, b):
    title, rest = without_box(text).split('\n\n', 1)
    return f'{title}\n\n{b}\n\n{rest}'


if __name__ == '__main__':
    (TEACHER / 'coverage.md').write_text(render(), encoding='utf-8', newline='\n')
    for page, b in boxes().items():
        f = DOCS / page
        f.write_text(with_box(f.read_text(encoding='utf-8'), b), encoding='utf-8', newline='\n')
