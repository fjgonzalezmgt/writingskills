---
name: write-articles-books
description: Create, edit, compile, QA, and package Spanish or English articles, newsletters, guides, manuals, courses, and books from bundled Quality Analytics LaTeX templates. Use when Codex needs to draft a technical article or long-form manuscript, standardize editorial structure, instantiate a LaTeX project, update metadata, apply Quality Analytics writing conventions, generate or reference figures, run LaTeX builds, inspect PDF output, or remove placeholders from article/book templates.
---

# Write Articles and Books

## Quick Start

Use this skill to turn a user brief into a polished LaTeX writing project based on the bundled templates.

Choose the template by deliverable:

- Article or newsletter: use `assets/templates/article/newsletter_template.tex`.
- Book, manual, guide, course, or long reference material: use `assets/templates/book/`.

For a new project, prefer the helper script:

```bash
python scripts/create_latex_project.py article --title "My Article" --output ./my-article --language en
python scripts/create_latex_project.py book --title "My Book" --output ./my-book --language en
```

Read these references only when needed:

- `references/document-patterns.md`: choose an article, newsletter, guide, manual, course, or book structure.
- `references/editorial-standards.md`: apply Quality Analytics editorial style, source discipline, and bilingual conventions.
- `references/template-guide.md`: use template variables, chapter roles, callouts, and LaTeX commands.
- `references/latex-qa-checklist.md`: troubleshoot builds, inspect PDFs, and decide whether the document is done.

## Workflow

1. Infer or confirm the deliverable, title, audience, language, tone, depth, author/byline, expected length, sources, must-include items, and must-avoid items. If the user writes in Spanish and does not specify a language, draft in Spanish.
2. Create or locate the project. For new work, run `scripts/create_latex_project.py`; for existing work, edit the user's current `.tex` files without reinitializing.
3. Build a short outline before drafting substantial content. For books, map the outline to the chapter files in `chapters/`.
4. Replace template placeholders and metadata. Do not leave bracket placeholders such as `[Tema clave 1]` in final work.
5. Preserve the template style files, color definitions, page geometry, callout commands, and image paths unless the user explicitly asks for a design change.
6. Put figures in `figs/` and reference them with relative paths such as `figs/name.png`.
7. Compile and verify the PDF whenever LaTeX tools are available. Prefer `python scripts/build_latex_project.py <project-or-main.tex>` for repeatable build and QA.
8. Report what changed, the main `.tex` file, the generated PDF path, and any residual warnings or missing tools.

## Editorial Brief

Use this compact brief internally before drafting long content:

```text
Deliverable:
Title:
Audience:
Language:
Depth:
Expected length:
Sources:
Must include:
Must avoid:
Output folder:
```

## Writing Guidance

For articles/newsletters:

- Open with a concise executive abstract.
- Keep sections focused and practical; use tables, figures, equations, and code only when they clarify the argument.
- Remove unused demo sections from the template rather than leaving empty examples.
- Use `references/document-patterns.md` when the user has not specified a structure.

For books/manuals:

- Keep `libro_generico.tex` or the renamed main file as the control file for metadata and chapter order.
- Use the chapter skeleton intentionally: introduction, context/fundamentals, main development, tools/methods, application/closure, glossary, and resources.
- Draft chapter by chapter for long manuscripts so compilation and review stay manageable.
- Use `references/editorial-standards.md` when writing Quality Analytics technical material.

## Source Discipline

- Do not invent standards, legal/regulatory claims, dates, statistics, quotes, or bibliographic entries.
- When the user provides sources, reflect them accurately and keep enough citation detail to create a bibliography later.
- When the topic depends on current standards, regulations, software versions, prices, or recent events, verify with authoritative sources before presenting claims as current.
- If sources are missing, write source-neutral prose or mark a short, explicit note for the user rather than fabricating references.

## LaTeX Rules

- Compile with `pdflatex -interaction=nonstopmode <main>.tex`; run twice for cross-references.
- If bibliography is added, use `bibtex <main>` between LaTeX runs.
- Do not place `[` immediately after `\\`; use `\\{}` before literal bracketed text or remove the brackets.
- Avoid accented characters inside comments in `lstlisting` code blocks; use ASCII comments there.
- Escape LaTeX-sensitive characters in user-provided titles and metadata: `&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`, and backslash.
- Check the first pages with `pdftotext -f 1 -l 2 -layout <pdf> -` when available, especially after title-page edits.

## Definition of Done

- Main `.tex` file and included chapter files contain no unresolved placeholders, TODO markers, or demo sections.
- Metadata, title page, author/byline, language, audience description, and rights notice match the user brief.
- Figures live under `figs/`, compile from relative paths, and have captions or nearby explanatory text when useful.
- LaTeX compiles successfully, preferably twice; bibliography is built when present.
- The first PDF pages were inspected with `pdftotext`, `pdfinfo`, or rendered page images when available.
- Any remaining warnings, missing tools, or intentional omissions are reported clearly.

## Bundled Resources

- `scripts/create_latex_project.py`: copies the correct template into a new project, renames the main file, creates `figs/`, and updates core title metadata.
- `scripts/build_latex_project.py`: detects/builds a project, runs LaTeX/BibTeX when available, scans logs and placeholders, and optionally extracts first-page text.
- `references/template-guide.md`: compact reference for available template fields, commands, and common fixes.
- `references/document-patterns.md`: editorial structures for common deliverables.
- `references/editorial-standards.md`: Quality Analytics writing, source, and bilingual standards.
- `references/latex-qa-checklist.md`: validation checklist and troubleshooting workflow.
- `assets/templates/article/`: article/newsletter template.
- `assets/templates/book/`: generic book template, style file, and chapter skeleton.
