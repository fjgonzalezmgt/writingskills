#!/usr/bin/env python3
"""Create a LaTeX article or book project from bundled skill templates."""

from __future__ import annotations

import argparse
import re
import shutil
import unicodedata
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = SKILL_ROOT / "assets" / "templates"


def slugify(value: str, fallback: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_value).strip("-").lower()
    return slug or fallback


def latex_escape(value: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in value)


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def copy_article(args: argparse.Namespace, output_dir: Path, slug: str) -> Path:
    source = TEMPLATE_ROOT / "article" / "newsletter_template.tex"
    output_dir.mkdir(parents=True, exist_ok=args.force)
    main = output_dir / f"{slug}.tex"
    shutil.copy2(source, main)
    (output_dir / "figs").mkdir(exist_ok=True)

    escaped_title = latex_escape(args.title)
    subtitle = latex_escape(args.subtitle) if args.subtitle else "Subtitulo descriptivo"
    subject = latex_escape(args.subject) if args.subject else escaped_title
    author = latex_escape(args.author) if args.author else "Francisco Gonzalez"

    text = main.read_text(encoding="utf-8")
    replacements = {
        "pdftitle={TITULO DEL NEWSLETTER}": f"pdftitle={{{escaped_title}}}",
        "pdfsubject={TEMA PRINCIPAL}": f"pdfsubject={{{subject}}}",
        r"\title{\textbf{TITULO PRINCIPAL}\\": rf"\title{{\textbf{{{escaped_title}}}\\",
        r"\large Subtitulo descriptivo}": rf"\large {subtitle}}}",
        "T\\'itulo Principal\\\\[0.15cm]Subt\\'itulo si aplica": f"{escaped_title}\\\\[0.15cm]{subtitle}",
        "Descripci\\'on o tema espec\\'ifico": subject,
        "Francisco Gonzalez\\\\Quality Analytics": f"{author}\\\\Quality Analytics",
        "{\\large\\bfseries Francisco Gonzalez}": f"{{\\large\\bfseries {author}}}",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    write_text(main, text)
    return main


def copy_book(args: argparse.Namespace, output_dir: Path, slug: str) -> Path:
    source = TEMPLATE_ROOT / "book"
    shutil.copytree(source, output_dir, dirs_exist_ok=args.force)

    original_main = output_dir / "libro_generico.tex"
    main = output_dir / f"{slug}.tex"
    if original_main.exists() and main != original_main:
        if main.exists() and not args.force:
            raise FileExistsError(f"Refusing to overwrite existing file: {main}")
        original_main.replace(main)

    (output_dir / "figs").mkdir(exist_ok=True)

    escaped_title = latex_escape(args.title)
    subtitle = latex_escape(args.subtitle) if args.subtitle else "Subtitulo con alcance, audiencia y objetivo"
    subject = latex_escape(args.subject) if args.subject else escaped_title
    author = latex_escape(args.author) if args.author else "Nombre del autor"

    text = main.read_text(encoding="utf-8")
    replacements = {
        r"\newcommand{\BookTitle}{Titulo del libro o material}": rf"\newcommand{{\BookTitle}}{{{escaped_title}}}",
        r"\newcommand{\BookTitleCover}{Titulo del libro o\\material en portada}": rf"\newcommand{{\BookTitleCover}}{{{escaped_title}}}",
        r"\newcommand{\BookSubtitle}{Subtitulo con alcance, audiencia y objetivo}": rf"\newcommand{{\BookSubtitle}}{{{subtitle}}}",
        r"\newcommand{\BookAuthor}{Nombre del autor}": rf"\newcommand{{\BookAuthor}}{{{author}}}",
        r"\newcommand{\BookPdfSubject}{Tema general del documento}": rf"\newcommand{{\BookPdfSubject}}{{{subject}}}",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    write_text(main, text)
    return main


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("article", "book"), help="Template type to instantiate.")
    parser.add_argument("--title", required=True, help="Document title.")
    parser.add_argument("--output", required=True, help="Destination project directory.")
    parser.add_argument("--slug", help="Main file name without extension. Defaults to a slug from the title.")
    parser.add_argument("--subtitle", help="Optional subtitle.")
    parser.add_argument("--subject", help="Optional PDF subject/topic metadata.")
    parser.add_argument("--author", help="Optional author name.")
    parser.add_argument("--force", action="store_true", help="Allow copying into an existing directory.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir = Path(args.output).expanduser().resolve()
    slug = slugify(args.slug or args.title, args.kind)

    if output_dir.exists() and not args.force:
        raise SystemExit(f"Output directory already exists. Re-run with --force to merge into it: {output_dir}")

    if args.kind == "article":
        main_file = copy_article(args, output_dir, slug)
    else:
        main_file = copy_book(args, output_dir, slug)

    print(f"Created {args.kind} project: {output_dir}")
    print(f"Main file: {main_file}")
    print(f"Compile: pdflatex -interaction=nonstopmode {main_file.name}")


if __name__ == "__main__":
    main()
