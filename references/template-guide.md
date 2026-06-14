# Template Guide

## Article/newsletter template

Asset: `assets/templates/article/newsletter_template.tex`

Use for technical articles, newsletters, short white papers, and focused guides.

Core fields to update:

- `pdftitle` and `pdfsubject` in `\hypersetup`.
- `pdfkeywords` when relevant.
- `\title`, `\author`, and `\date`.
- Title page title, subtitle, description box, author block, date, and key topics.
- `abstract` and all sample sections.

Style notes:

- Corporate colors are `qaBlue`, `qaGold`, `qaInk`, `qaSoft`, and `qaLine`.
- Keep images under `figs/`.
- Use `longtable` for multipage comparison tables.
- Set `\includecodesectiontrue` only when code examples are actually part of the article.

## Book template

Assets:

- `assets/templates/book/libro_generico.tex`
- `assets/templates/book/generic_book_style.tex`
- `assets/templates/book/chapters/*.tex`

Use for books, manuals, implementation guides, courses, and long reference documents.

Main metadata commands:

- `\BookTitle`
- `\BookTitleCover`
- `\BookSubtitle`
- `\BookEdition`
- `\BookAuthor`
- `\BookAuthorRole`
- `\BookLocation`
- `\BookSummary`
- `\BookFocus`
- `\BookPdfSubject`
- `\BookBrand`
- `\BookSeries`
- `\BookLabel`
- `\BookCopyrightYear`

The project generator can update these fields with:

```bash
python scripts/create_latex_project.py book --title "Title" --output ./book --subtitle "Subtitle" --author "Author" --author-role "Role" --description "Summary" --brand "Quality Analytics" --series "SERIES" --label "GUIDE" --language en
```

Chapter roles:

- `00_introduccion.tex`: promise, scope, audience, how to use the material.
- `01_contexto_y_fundamentos.tex`: background, definitions, why the topic matters.
- `02_desarrollo_del_tema.tex`: main conceptual development.
- `03_herramientas_o_metodos.tex`: frameworks, methods, tools, examples.
- `04_aplicacion_y_cierre.tex`: implementation, synthesis, recommendations.
- `05_glosario.tex`: definitions.
- `06_recursos.tex`: references, further reading, checklists, or appendices.

Useful callouts:

- `\BookNote{}`
- `\BookWarning{}`
- `\BookAlert{}`
- `\BookPractice{}`
- `\BookTip{}`

## Compilation

Article:

```bash
pdflatex -interaction=nonstopmode article-name.tex
pdflatex -interaction=nonstopmode article-name.tex
```

Book:

```bash
pdflatex -interaction=nonstopmode book-name.tex
pdflatex -interaction=nonstopmode book-name.tex
```

With bibliography:

```bash
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Preferred automated QA:

```bash
python scripts/build_latex_project.py <project-or-main.tex>
python scripts/build_latex_project.py <project-or-main.tex> --strict
python scripts/build_latex_project.py <project-or-main.tex> --no-compile
```

## Common fixes

- `Missing number` or `Illegal unit of measure`: remove bracketed text immediately after `\\`, or write `\\{}` first.
- `Invalid UTF-8 byte sequence` in code blocks: remove accented characters from comments inside `lstlisting`.
- Missing figures: create `figs/` beside the main `.tex` file and use relative image paths.
- Tables too wide: reduce `p{...}` widths, use smaller text inside the table, or split the table.
