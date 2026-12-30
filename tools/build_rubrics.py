"""Write docs/resources/rubrics.md and copy the rubric PDF, from the DIT_Rubrics folder of the rubrics repo.

    python tools/build_rubrics.py "C:/Code Projects/Rubrics/DIT_Rubrics" "C:/Code Projects/Marking_Tools/Rubric_Generator"

The page is rewritten whole, so never edit it by hand. Change the rubric in the rubrics repo instead,
print its PDF there (`rubrics.py pdf`), then run this. Needs that generator's Python packages.
"""
import dataclasses
import shutil
import sys
from pathlib import Path

import yaml

DOCS = Path(__file__).resolve().parent.parent / 'docs'
GROUPS = {
    'Every project': ['usr', 'dep', 'com', 'saf', 'use', 'evl'],
    'Your process and materials': ['ivt', 'mat'],
    'Designers and the world': ['wor-practice', 'wor-responsibilities', 'wor-innovation'],
}


def main(rubrics, generator):
    sys.path.insert(0, str(generator))
    from builder import course as course_mod, model, site

    course = course_mod.load_course(rubrics)
    entry = course.pdfs[0]
    syllabus = yaml.safe_load((rubrics / 'syllabus' / f"{entry['syllabus']}.yaml").read_text(encoding='utf-8'))
    sheets = {}
    for rel in entry['topics']:
        s = model.load_sheet(rubrics / rel, syllabus)
        sheets[s.id] = dataclasses.replace(s, title=f'{s.title} ({s.outcome})')
    named = [i for ids in GROUPS.values() for i in ids]
    if sorted(named) != sorted(sheets):
        sys.exit(f'GROUPS and the rubric do not match: {sorted(set(named) ^ set(sheets))}')

    pdf = entry['name'] + '.pdf'
    (DOCS / 'files' / 'rubrics').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(rubrics / 'out' / pdf, DOCS / 'files' / 'rubrics' / pdf)
    out = ['# Rubrics', '',
           'These rubrics describe what you can do across all of your design projects, not in one task.', '',
           'Open a rubric and read the levels from left to right, starting at Emerging. The level where most of the statements '
           'are true for you is where you are now, and the next level is your next step. Compare it with your own earlier work, not with anyone else\'s.', '',
           f'[All rubrics to print (PDF)](../files/rubrics/{pdf}){{ .md-button }}', '']
    for name, ids in GROUPS.items():
        out += [f'## {name}', '', site.render_sheets_markdown([sheets[i] for i in ids], course.ladder).rstrip('\n'), '']
    (DOCS / 'resources' / 'rubrics.md').write_text('\n'.join(out), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
