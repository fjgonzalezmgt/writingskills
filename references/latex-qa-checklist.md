# LaTeX QA Checklist

Use this reference before delivering a final PDF or when a LaTeX build fails.

## Build Flow

1. Identify the main `.tex` file. For generated projects, use the renamed main file in the project root.
2. Run `pdflatex -interaction=nonstopmode <main>.tex`.
3. If bibliography is present, run `bibtex <main>` and then run `pdflatex` twice more.
4. If no bibliography is present, run `pdflatex` twice total for cross-references.
5. Inspect the `.log` file for fatal errors, missing files, undefined control sequences, overfull boxes, and unresolved references.
6. Inspect the first pages with `pdftotext -f 1 -l 2 -layout <pdf> -` when available.

Prefer:

```bash
python scripts/build_latex_project.py <project-or-main.tex>
```

## Placeholder Scan

Before final delivery, search all `.tex` files for:

- Bracket placeholders such as `[Tema clave 1]`.
- Template text such as `Titulo del libro`, `Subtitulo descriptivo`, `Aqui va`, `Una o dos lineas`, `Nombre del autor`.
- `TODO`, `TBD`, `FIXME`, or `pendiente`.
- Demo sections, dummy equations, dummy tables, or example figures not adapted to the user's topic.

## Common Fixes

- `Missing number` or `Illegal unit of measure`: remove bracketed text immediately after `\\`, or write `\\{}` before the bracket.
- `Undefined control sequence`: check custom macros, missing packages, and copied commands from other templates.
- Missing figures: ensure files are under `figs/` and referenced with relative paths.
- Tables too wide: reduce `p{...}` widths, use `\small`, split columns, or switch to a multipage `longtable`.
- Encoding errors in listings: remove accented characters from comments inside `lstlisting`.
- Duplicate destination warnings: check page anchors around custom title pages.

## Delivery Notes

Report:

- Main `.tex` path.
- PDF path, if created.
- Whether LaTeX and BibTeX ran successfully.
- Any remaining warnings that affect layout, references, citations, or missing assets.
