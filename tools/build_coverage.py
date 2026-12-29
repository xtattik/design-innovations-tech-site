"""Write teacher/coverage.md from teacher/coverage.yaml.

    python tools/build_coverage.py
"""
from pathlib import Path

import yaml

TEACHER = Path(__file__).resolve().parent.parent / 'teacher'


def render():
    topics = yaml.safe_load((TEACHER / 'coverage.yaml').read_text(encoding='utf-8'))['topics']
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


if __name__ == '__main__':
    (TEACHER / 'coverage.md').write_text(render(), encoding='utf-8', newline='\n')
