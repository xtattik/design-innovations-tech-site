"""Checks that catch the mistakes we're most likely to make. Run: python -m pytest"""
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
sys.path.insert(0, str(ROOT / 'tools'))
import build_coverage  # noqa: E402

LEVELS = ['Emerging', 'Developing', 'Competent', 'Proficient', 'Mastery']
TOPICS = [p for p in sorted((DOCS / 'learn').glob('*.md')) if p.name != 'index.md']
WORKSHOPS = [p for p in sorted((DOCS / 'workshops').glob('*.md')) if p.name != 'index.md']
# How many content points each focus area has in the NESA Stage 5 syllabus (checked 29 December 2026).
SYLLABUS = {'de': 7, 'dp': 9, 'ie': 13, 'inv': 10, 'idg': 9, 'pr': 4, 'ev': 5, 'ut': 5, 'at': 7}


def read(p):
    return p.read_text(encoding='utf-8')


def test_every_content_point_has_one_home():
    topics = yaml.safe_load(read(ROOT / 'teacher' / 'coverage.yaml'))['topics']
    codes = [c for t in topics for c in t['points']]
    assert sorted(codes) == sorted(f'{area}-{n:02}' for area, count in SYLLABUS.items() for n in range(1, count + 1))


def test_coverage_matches_the_pages():
    topics = yaml.safe_load(read(ROOT / 'teacher' / 'coverage.yaml'))['topics']
    assert sorted(t['page'] for t in topics if t.get('page')) == [p.name for p in TOPICS]
    assert read(ROOT / 'teacher' / 'coverage.md') == build_coverage.render(), 'run tools/build_coverage.py'


def test_syllabus_boxes_match_the_coverage_file():
    data = build_coverage.load()
    homes = [c for t in data['topics'] for c in t['points']]
    assert sorted(c for points in data['outcomes'].values() for c in points) == sorted(homes)
    pages = build_coverage.boxes()
    for page, box in pages.items():
        assert box in read(DOCS / page), (page, 'run tools/build_coverage.py')
    with_box = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob('*.md') if build_coverage.START in read(p)}
    assert with_box == set(pages) and len([p for p in pages if p.startswith('workshops/')]) == len(WORKSHOPS)


def test_topic_pages_have_a_question_for_each_level_and_key_words():
    for p in TOPICS:
        text = read(p)
        section = text.split('## Test yourself')[1].split('## Key words')
        assert re.findall(r'^\d\. \*\*(\w+)\.\*\*', section[0], re.M) == LEVELS, p.name
        assert re.findall(r'"Answer (\d)"', text) == list('12345'), p.name
        assert len(section) == 2, p.name


def test_workshops_have_a_practice_piece_and_sign_off():
    for p in WORKSHOPS:
        assert '**Practice piece:**' in read(p) and '## Sign-off' in read(p), p.name


def test_terminology():
    # nesa.nsw.edu.au: "Aboriginal and Torres Strait Islander"; and no grade letters or grade-scale words for students
    bad = re.compile(r'First Nations|\bATSI\b|\bAboriginals\b|Indigenous Australian|\b[A-E] grade\b|\bgrade [A-E]\b|A[–-]E\b')
    for p in [*DOCS.rglob('*.md'), *(ROOT / 'teacher').glob('*.md'), ROOT / 'README.md']:
        assert not bad.search(read(p)), (p.name, bad.search(read(p)))


def test_student_pages_talk_about_learning_not_marks():
    # Students see strengths and next steps, not marks. "Mark the line" and "trade marks" are fine.
    bad = re.compile(r"(your|my|better|lose|losing|more|full|extra|good|for|get|gets) marks\b|\bmarker\b|\bmarked with\b|how it's marked|"
                     r'marks? (yourself|themselves)|\b(your|final|better|good) grades?\b|not a mark\b', re.I)
    for p in [*DOCS.rglob('*.md'), *(ROOT / 'tools' / 'folio').glob('*.md'), *(ROOT / 'tools' / 'sheets').glob('*.md'), *(ROOT / 'tools' / 'portfolio').glob('*.yaml')]:
        assert not bad.search(read(p)), (p.name, bad.search(read(p)))


def test_site_builds_with_no_broken_links(tmp_path):
    r = subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--strict', '--site-dir', str(tmp_path / 'site')],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_teacher_links():
    for p in [*(ROOT / 'teacher').glob('*.md'), ROOT / 'README.md']:
        for link in re.findall(r'\]\((?!https?:|#)([^)#]+)', read(p)):
            assert (p.parent / link).exists(), (p.name, link)


def test_portfolio_files_are_up_to_date():
    # Every question has to be in every Word document and slide deck. If this fails, run: python tools/build_portfolio.py
    docx, pptx = pytest.importorskip('docx'), pytest.importorskip('pptx')
    data = yaml.safe_load(read(ROOT / 'tools' / 'portfolio' / 'creative-cycle.yaml'))
    parts = [p for s in data['sections'] for p in s['parts']]
    folder = DOCS / 'files' / 'portfolio'
    for version in ('full', 'short'):
        assert (folder / f'creative-cycle-{version}.pdf').stat().st_size > 50_000
        word = docx.Document(folder / f'creative-cycle-{version}.docx')
        deck = pptx.Presentation(folder / f'creative-cycle-{version}.pptx')
        texts = {'Word': [p.text for p in word.paragraphs],
                 'slides': [p.text for s in deck.slides for shape in s.shapes if shape.has_text_frame for p in shape.text_frame.paragraphs]}
        for kind, found in texts.items():
            for part in [*parts, data['reflection']]:
                assert set(part['think']) <= set(found), (kind, version, part['name'])
                assert (set(part['why']) <= set(found)) == (version == 'full'), (kind, version, part['name'])


def test_printed_sheets_match_the_pages():
    for p in (ROOT / 'tools' / 'sheets').glob('*.md'):
        assert (DOCS / 'files' / f'{p.stem}.pdf').exists(), (p.name, 'run tools/build_folio.py')

    def questions(p):
        return re.findall(r'^\| \*\*[^|]+\?\*\*(?: \|[^|]+){5} \|$', read(p), re.M)
    page = questions(DOCS / 'projects' / 'choose-your-project.md')
    assert len(page) == 4 and page == questions(ROOT / 'tools' / 'sheets' / 'choose-your-project.md')
