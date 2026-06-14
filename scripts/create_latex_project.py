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


def escaped_arg(args: argparse.Namespace, name: str, default: str) -> str:
    value = getattr(args, name)
    return latex_escape(value) if value else default


def replace_many(text: str, replacements: dict[str, str]) -> str:
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def apply_article_language(text: str, language: str) -> str:
    if language != "en":
        return text

    replacements = {
        r"\usepackage[spanish,es-nodecimaldot]{babel}": r"\usepackage[english]{babel}",
        r"Publicaci\'on para newsletter t\'ecnico": "Technical newsletter publication",
        r"Sitio web o informaci\'on adicional de contacto": "Website or additional contact information",
    }
    return replace_many(text, replacements)


def apply_book_language(style_path: Path, language: str) -> None:
    if language != "en":
        return

    text = style_path.read_text(encoding="utf-8")
    replacements = {
        r"\usepackage[spanish,es-nodecimaldot]{babel}": r"\usepackage[english]{babel}",
        "\\makeatletter\n\\addto\\extrasspanish{\\def\\es@scroman#1{#1}}\n\\makeatother": "% Spanish roman numeral hook omitted for English builds.",
        r"\textbf{Interpretacion:}": r"\textbf{Interpretation:}",
        r"\newcommand{\BookNote}[1]{\bookCallout{Nota}{bookBlue}{#1}}": r"\newcommand{\BookNote}[1]{\bookCallout{Note}{bookBlue}{#1}}",
        r"\newcommand{\BookWarning}[1]{\bookCallout{Advertencia}{bookWarn}{#1}}": r"\newcommand{\BookWarning}[1]{\bookCallout{Warning}{bookWarn}{#1}}",
        r"\newcommand{\BookAlert}[1]{\bookCallout{Alerta}{bookAlert}{#1}}": r"\newcommand{\BookAlert}[1]{\bookCallout{Alert}{bookAlert}{#1}}",
        r"\newcommand{\BookPractice}[1]{\bookCallout{Practica recomendada}{bookPractice}{#1}}": r"\newcommand{\BookPractice}[1]{\bookCallout{Recommended practice}{bookPractice}{#1}}",
        r"\textbf{Enfoque:}": r"\textbf{Focus:}",
        "Publicacion especializada |": "Specialized publication |",
        "Esta obra se distribuye bajo la licencia Creative Commons Atribucion-NoComercial-SinDerivadas 4.0 Internacional (CC BY-NC-ND 4.0).": "This work is distributed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International license (CC BY-NC-ND 4.0).",
        r"\textbf{Usted es libre de:}": r"\textbf{You are free to:}",
        "Compartir --- copiar y redistribuir el material en cualquier medio o formato.": "Share --- copy and redistribute the material in any medium or format.",
        r"\textbf{Bajo las siguientes condiciones:}": r"\textbf{Under the following conditions:}",
        "Atribucion --- debe dar credito adecuado al autor.": "Attribution --- give appropriate credit to the author.",
        "No Comercial --- no puede utilizar el material con fines comerciales.": "NonCommercial --- do not use the material for commercial purposes.",
        "Sin Derivadas --- no puede modificar, transformar ni construir a partir del material.": "NoDerivatives --- do not modify, transform, or build upon the material.",
        "Para usos comerciales, adaptaciones o distribucion institucional, contactar al autor.": "For commercial use, adaptations, or institutional distribution, contact the author.",
        r"\chapter*{Resumen Ejecutivo}": r"\chapter*{Executive Summary}",
        r"\addcontentsline{toc}{chapter}{Resumen Ejecutivo}": r"\addcontentsline{toc}{chapter}{Executive Summary}",
        r"\textbf{Publicado por:}": r"\textbf{Published by:}",
    }
    write_text(style_path, replace_many(text, replacements))


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def copy_article(args: argparse.Namespace, output_dir: Path, slug: str) -> Path:
    source = TEMPLATE_ROOT / "article" / "newsletter_template.tex"
    output_dir.mkdir(parents=True, exist_ok=args.force)
    main = output_dir / f"{slug}.tex"
    shutil.copy2(source, main)
    (output_dir / "figs").mkdir(exist_ok=True)

    escaped_title = latex_escape(args.title)
    subtitle_default = "Descriptive subtitle" if args.language == "en" else "Subtitulo descriptivo"
    audience_default = "Audience and brief content description" if args.language == "en" else "Publico objetivo y descripcion breve del contenido"
    description_default = "One or two lines describing the content and value of the document" if args.language == "en" else "Una o dos lineas describiendo el contenido y valor del documento"
    subtitle = escaped_arg(args, "subtitle", subtitle_default)
    subject = escaped_arg(args, "subject", escaped_title)
    author = escaped_arg(args, "author", "Francisco Gonzalez")
    audience = escaped_arg(args, "audience", audience_default)
    description = escaped_arg(args, "description", description_default)
    keywords = escaped_arg(args, "keywords", "")
    topic_values = [item.strip() for item in (args.keywords or "").split(",") if item.strip()]
    topic_one = latex_escape(topic_values[0]) if topic_values else subject
    topic_two = latex_escape(topic_values[1]) if len(topic_values) > 1 else ("Practical application" if args.language == "en" else "Aplicacion practica")
    subject_block = f"pdfsubject={{{subject}}}"
    if keywords:
        subject_block = f"{subject_block},\n  pdfkeywords={{{keywords}}}"

    text = main.read_text(encoding="utf-8")
    replacements = {
        "pdftitle={TITULO DEL NEWSLETTER}": f"pdftitle={{{escaped_title}}}",
        "pdfsubject={TEMA PRINCIPAL}": subject_block,
        r"\title{\textbf{TITULO PRINCIPAL}\\": rf"\title{{\textbf{{{escaped_title}}}\\",
        r"\large Subtitulo descriptivo}": rf"\large {subtitle}}}",
        "T\\'itulo Principal\\\\[0.15cm]Subt\\'itulo si aplica": f"{escaped_title}\\\\[0.15cm]{subtitle}",
        "Descripci\\'on o tema espec\\'ifico": subject,
        "Francisco Gonzalez\\\\Quality Analytics": f"{author}\\\\Quality Analytics",
        "{\\large\\bfseries Francisco Gonzalez}": f"{{\\large\\bfseries {author}}}",
        r"\textbf{P\'ublico objetivo y descripci\'on breve del contenido}\\{}": rf"\textbf{{{audience}}}\\{{}}",
        "Una o dos l\\'ineas describiendo el contenido y valor del documento": description,
        r"{\small\color{qaBlue}[Tema clave 1]}": rf"{{\small\color{{qaBlue}}{topic_one}}}",
        r"{\small\color{qaBlue}[Tema clave 2]}": rf"{{\small\color{{qaBlue}}{topic_two}}}",
    }
    text = apply_article_language(replace_many(text, replacements), args.language)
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
    if args.language == "en":
        defaults = {
            "subtitle": "Subtitle with scope, audience, and objective",
            "edition": "First edition, month 2026",
            "author": "Author name",
            "author_role": "Brief author profile or role",
            "location": "Guatemala",
            "description": "Executive summary of the material. Briefly explain what it covers, who it was written for, and what practical or conceptual value it offers.",
            "focus": "conceptual clarity, application, judgment, and structure",
            "brand": "Brand, company, or publishing imprint",
            "series": "EDITORIAL SERIES OR COLLECTION",
            "label": "REFERENCE MATERIAL",
        }
    else:
        defaults = {
            "subtitle": "Subtitulo con alcance, audiencia y objetivo",
            "edition": "Primera edicion, mes 2026",
            "author": "Nombre del autor",
            "author_role": "Perfil o descripcion breve del autor",
            "location": "Guatemala",
            "description": "Resumen ejecutivo del material. Explica de forma breve de que trata, para quien fue escrito y que tipo de utilidad practica o conceptual ofrece.",
            "focus": "claridad conceptual, aplicacion, criterio y estructura",
            "brand": "Nombre de marca, empresa o sello editorial",
            "series": "SERIE O COLECCION EDITORIAL",
            "label": "MATERIAL DE REFERENCIA",
        }

    subtitle = escaped_arg(args, "subtitle", defaults["subtitle"])
    edition = escaped_arg(args, "edition", defaults["edition"])
    subject = escaped_arg(args, "subject", escaped_title)
    author = escaped_arg(args, "author", defaults["author"])
    author_role = escaped_arg(args, "author_role", defaults["author_role"])
    location = escaped_arg(args, "location", defaults["location"])
    summary = escaped_arg(args, "description", defaults["description"])
    focus = escaped_arg(args, "focus", defaults["focus"])
    brand = escaped_arg(args, "brand", defaults["brand"])
    series = escaped_arg(args, "series", defaults["series"])
    label = escaped_arg(args, "label", defaults["label"])
    copyright_year = escaped_arg(args, "copyright_year", "2026")

    text = main.read_text(encoding="utf-8")
    replacements = {
        r"\newcommand{\BookTitle}{Titulo del libro o material}": rf"\newcommand{{\BookTitle}}{{{escaped_title}}}",
        r"\newcommand{\BookTitleCover}{Titulo del libro o\\material en portada}": rf"\newcommand{{\BookTitleCover}}{{{escaped_title}}}",
        r"\newcommand{\BookSubtitle}{Subtitulo con alcance, audiencia y objetivo}": rf"\newcommand{{\BookSubtitle}}{{{subtitle}}}",
        r"\newcommand{\BookEdition}{Primera edicion, mes 2026}": rf"\newcommand{{\BookEdition}}{{{edition}}}",
        r"\newcommand{\BookAuthor}{Nombre del autor}": rf"\newcommand{{\BookAuthor}}{{{author}}}",
        r"\newcommand{\BookAuthorRole}{Perfil o descripcion breve del autor}": rf"\newcommand{{\BookAuthorRole}}{{{author_role}}}",
        r"\newcommand{\BookLocation}{Guatemala}": rf"\newcommand{{\BookLocation}}{{{location}}}",
        r"\newcommand{\BookSummary}{Resumen ejecutivo del material. Explica de forma breve de que trata, para quien fue escrito y que tipo de utilidad practica o conceptual ofrece.}": rf"\newcommand{{\BookSummary}}{{{summary}}}",
        r"\newcommand{\BookFocus}{claridad conceptual, aplicacion, criterio y estructura}": rf"\newcommand{{\BookFocus}}{{{focus}}}",
        r"\newcommand{\BookPdfSubject}{Tema general del documento}": rf"\newcommand{{\BookPdfSubject}}{{{subject}}}",
        r"\newcommand{\BookBrand}{Nombre de marca, empresa o sello editorial}": rf"\newcommand{{\BookBrand}}{{{brand}}}",
        r"\newcommand{\BookSeries}{SERIE O COLECCION EDITORIAL}": rf"\newcommand{{\BookSeries}}{{{series}}}",
        r"\newcommand{\BookLabel}{MATERIAL DE REFERENCIA}": rf"\newcommand{{\BookLabel}}{{{label}}}",
        r"\newcommand{\BookCopyrightYear}{2026}": rf"\newcommand{{\BookCopyrightYear}}{{{copyright_year}}}",
    }
    write_text(main, replace_many(text, replacements))
    apply_book_language(output_dir / "generic_book_style.tex", args.language)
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
    parser.add_argument("--audience", help="Optional article audience label or description.")
    parser.add_argument("--description", help="Optional title-page description or book executive summary.")
    parser.add_argument("--keywords", help="Optional comma-separated PDF keywords or article key topics.")
    parser.add_argument("--edition", help="Optional book edition label.")
    parser.add_argument("--author-role", dest="author_role", help="Optional book author role/profile.")
    parser.add_argument("--location", help="Optional book publication location.")
    parser.add_argument("--focus", help="Optional book focus line.")
    parser.add_argument("--brand", help="Optional book brand, company, or imprint.")
    parser.add_argument("--series", help="Optional book series or collection.")
    parser.add_argument("--label", help="Optional book cover label.")
    parser.add_argument("--copyright-year", dest="copyright_year", help="Optional copyright year.")
    parser.add_argument("--language", choices=("es", "en"), default="es", help="Template language defaults and babel setting.")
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
