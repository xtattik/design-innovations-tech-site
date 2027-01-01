# Design Innovation Technology, Stage 5

A course site for NSW Stage 5 Design Innovation Technology: projects, short topic pages, workshops and rubrics. Students work on real projects at their own speed.

**This is a first draft, ready to change.** Start with [the January meeting notes](teacher/january-meeting.md).

## Where things are

| Folder | What's in it |
| --- | --- |
| `docs/` | The student website. Each page is a Markdown file |
| `docs/projects/` | Project 1 and the idea library |
| `docs/learn/` | Topic pages |
| `docs/workshops/` | One page for each tool or skill |
| `teacher/` | [Teacher notes](teacher/README.md): Term 1 plan, workshop cards, safety, coverage. Not on the website |
| `tools/` | Scripts that make the diagrams, folio, rubrics page and coverage table |
| `mkdocs.yml` | The site's settings and menu |

**This repository is public.** Never add student names, results or photos, staff details, or passwords.

## Change a page

On GitHub, open the file, select the pencil, make your change and commit it. The site updates a minute or two after the change reaches `main`, once Cloudflare is connected.

To add a page, make a new `.md` file and add it to `nav:` in `mkdocs.yml`.

On the Learn pages, each `##` heading opens and closes its own section. `docs/javascripts/sections.js` does this, so write the page as normal. Links to a heading open the right section, and everything prints.

On student pages, write about strengths, understanding and next steps, never marks, grades or how students compare with each other. A test checks for the most common slips.

## See it on your computer

Needs Python 3.10 or newer. In the project folder:

```
python -m venv venv
venv\Scripts\pip install -r requirements-dev.txt
venv\Scripts\python -m mkdocs serve
```

Then open http://127.0.0.1:8000. On a Mac or Linux, use `venv/bin/` instead of `venv\Scripts\`.

Check everything with `venv\Scripts\python -m pytest`.

## Make the generated files again

| Change | Run |
| --- | --- |
| Folio: `tools/folio/project-1.md` | `python tools/build_folio.py project-1` |
| Printed sheets: `tools/sheets/team-kick-off.md` | `python tools/build_folio.py team-kick-off` |
| Project portfolio (PDF, Word and slides): `tools/portfolio/creative-cycle.yaml` | `python tools/build_portfolio.py` |
| Diagrams: `tools/diagrams.py` | `python tools/diagrams.py` |
| Coverage and the syllabus mapping boxes: `teacher/coverage.yaml` | `python tools/build_coverage.py` |
| Rubrics (from the separate rubrics repository) | `python tools/build_rubrics.py <DIT_Rubrics folder> <Rubric_Generator folder>` |

## Put it online (Cloudflare Workers)

Do this once:

1. In the Cloudflare dashboard, go to **Workers & Pages**, create an application, and import this repository.
2. Name it `design-innovations-tech-site`. It must match `name` in `wrangler.jsonc`.
3. Build command: `pip install -r requirements.txt && mkdocs build`
4. Deploy command: `npx wrangler deploy`
5. Save and deploy.

After that, each change to `main` goes live by itself.
