---
name: write-articles-books
description: Create Spanish or English articles, newsletters, guides, manuals, and books from bundled Quality Analytics LaTeX templates. Use when Codex needs to draft, adapt, structure, compile, or package a technical article/newsletter or a longer book/manual/course using the article and generic book templates in this skill.
---

# Write Articles and Books

## Quick Start

Use this skill to turn a user brief into a polished LaTeX writing project based on the bundled templates.

Choose the template by deliverable:

- Article or newsletter: use `assets/templates/article/newsletter_template.tex`.
- Book, manual, guide, course, or long reference material: use `assets/templates/book/`.

For a new project, prefer the helper script:

```bash
python scripts/create_latex_project.py article --title "My Article" --output ./my-article
python scripts/create_latex_project.py book --title "My Book" --output ./my-book
```

Read `references/template-guide.md` when you need template variables, chapter roles, callouts, or LaTeX troubleshooting details.

## Workflow

1. Infer or confirm the deliverable, audience, language, tone, depth, author/byline, and expected length. If the user writes in Spanish and does not specify a language, draft in Spanish.
2. Create or locate the project. For new work, run `scripts/create_latex_project.py`; for existing work, edit the user's current `.tex` files without reinitializing.
3. Build a short outline before drafting substantial content. For books, map the outline to the chapter files in `chapters/`.
4. Replace template placeholders and metadata. Do not leave bracket placeholders such as `[Tema clave 1]` in final work.
5. Preserve the template style files, color definitions, page geometry, callout commands, and image paths unless the user explicitly asks for a design change.
6. Put figures in `figs/` and reference them with relative paths such as `figs/name.png`.
7. Compile and verify the PDF whenever LaTeX tools are available.

## Writing Guidance

For articles/newsletters:

- Open with a concise executive abstract.
- Keep sections focused and practical; use tables, figures, equations, and code only when they clarify the argument.
- Remove unused demo sections from the template rather than leaving empty examples.

For books/manuals:

- Keep `libro_generico.tex` or the renamed main file as the control file for metadata and chapter order.
- Use the chapter skeleton intentionally: introduction, context/fundamentals, main development, tools/methods, application/closure, glossary, and resources.
- Draft chapter by chapter for long manuscripts so compilation and review stay manageable.

## LaTeX Rules

- Compile with `pdflatex -interaction=nonstopmode <main>.tex`; run twice for cross-references.
- If bibliography is added, use `bibtex <main>` between LaTeX runs.
- Do not place `[` immediately after `\\`; use `\\{}` before literal bracketed text or remove the brackets.
- Avoid accented characters inside comments in `lstlisting` code blocks; use ASCII comments there.
- Escape LaTeX-sensitive characters in user-provided titles and metadata: `&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`, and backslash.
- Check the first pages with `pdftotext -f 1 -l 2 -layout <pdf> -` when available, especially after title-page edits.

## Bundled Resources

- `scripts/create_latex_project.py`: copies the correct template into a new project, renames the main file, creates `figs/`, and updates core title metadata.
- `references/template-guide.md`: compact reference for available template fields, commands, and common fixes.
- `assets/templates/article/`: article/newsletter template.
- `assets/templates/book/`: generic book template, style file, and chapter skeleton.
