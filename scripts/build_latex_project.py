#!/usr/bin/env python3
"""Build and QA a LaTeX article or book project."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


PLACEHOLDER_PATTERNS = [
    re.compile(r"\[(?:Tema clave|Segunda Secci|Subsecci|Aqui|Aqu.|Contenido|Continua|Texto explicativo|CORCHETES)[^\]\n]*\]", re.IGNORECASE),
    re.compile(r"\b(?:TODO|TBD|FIXME)\b"),
    re.compile(r"\bpendiente\b", re.IGNORECASE),
    re.compile(r"Titulo del (?:libro|newsletter)|TITULO PRINCIPAL|Subtitulo descriptivo|Nombre del autor", re.IGNORECASE),
    re.compile(r"Tema general del documento|Tema principal|Una o dos l\\?'?ineas|Escribe aqu\\?'?i", re.IGNORECASE),
    re.compile(r"y\s*=\s*mx\s*\+\s*b"),
]

LOG_ERROR_PATTERNS = [
    "LaTeX Error:",
    "Undefined control sequence",
    "Emergency stop",
    "Fatal error",
    "File ended while scanning",
]

LOG_WARNING_PATTERNS = [
    "LaTeX Warning:",
    "Package natbib Warning:",
    "Package hyperref Warning:",
    "Overfull \\hbox",
    "Underfull \\hbox",
    "Citation",
    "Reference",
]


@dataclass
class CommandResult:
    command: list[str]
    returncode: int
    output: str


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def find_main_tex(target: Path, explicit_main: str | None) -> Path:
    target = target.expanduser().resolve()

    if explicit_main:
        main = Path(explicit_main)
        if not main.is_absolute():
            main = target / main if target.is_dir() else target.parent / main
        if not main.exists():
            raise FileNotFoundError(f"Main TeX file not found: {main}")
        return main.resolve()

    if target.is_file():
        if target.suffix.lower() != ".tex":
            raise ValueError(f"Expected a .tex file, got: {target}")
        return target

    if not target.is_dir():
        raise FileNotFoundError(f"Project path not found: {target}")

    candidates = [
        item
        for item in sorted(target.glob("*.tex"))
        if item.name not in {"generic_book_style.tex"} and "\\documentclass" in read_text(item)
    ]
    if not candidates:
        raise FileNotFoundError(f"No root .tex file with \\documentclass found in: {target}")
    if len(candidates) > 1:
        names = ", ".join(item.name for item in candidates)
        raise ValueError(f"Multiple main .tex candidates found ({names}). Re-run with --main.")
    return candidates[0].resolve()


def run_command(command: list[str], cwd: Path) -> CommandResult:
    completed = subprocess.run(
        command,
        cwd=str(cwd),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return CommandResult(command=command, returncode=completed.returncode, output=completed.stdout)


def output_tail(output: str, limit: int = 10) -> str:
    lines = [line.rstrip() for line in output.splitlines() if line.strip()]
    if not lines:
        return ""
    return " | ".join(lines[-limit:])


def project_tex_files(project_dir: Path) -> list[Path]:
    ignored_dirs = {".git", "__pycache__"}
    files: list[Path] = []
    for item in project_dir.rglob("*.tex"):
        if any(part in ignored_dirs for part in item.parts):
            continue
        files.append(item)
    return sorted(files)


def scan_placeholders(project_dir: Path) -> list[str]:
    findings: list[str] = []
    for tex_file in project_tex_files(project_dir):
        for number, line in enumerate(read_text(tex_file).splitlines(), start=1):
            if line.lstrip().startswith("%"):
                continue
            for pattern in PLACEHOLDER_PATTERNS:
                if pattern.search(line):
                    rel = tex_file.relative_to(project_dir)
                    findings.append(f"{rel}:{number}: {line.strip()}")
                    break
    return findings


def bibliography_needed(main_file: Path) -> bool:
    project_dir = main_file.parent
    text = read_text(main_file)
    has_bib_file = any(project_dir.glob("*.bib"))
    has_bib_command = "\\bibliography{" in text or "\\addbibresource{" in text
    has_citation = "\\cite" in text
    return has_bib_file and (has_bib_command or has_citation)


def parse_log(log_file: Path) -> tuple[list[str], list[str]]:
    if not log_file.exists():
        return [], []

    errors: list[str] = []
    warnings: list[str] = []
    for line in read_text(log_file).splitlines():
        stripped = line.strip()
        if stripped.startswith("!") or any(pattern in stripped for pattern in LOG_ERROR_PATTERNS):
            errors.append(stripped)
        elif any(pattern in stripped for pattern in LOG_WARNING_PATTERNS):
            warnings.append(stripped)
    return errors, warnings


def inspect_pdf_text(pdf_file: Path, pages: int) -> tuple[str | None, str | None]:
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        return None, "pdftotext not found; skipped first-page text inspection."
    if not pdf_file.exists():
        return None, f"PDF not found: {pdf_file}"

    result = run_command(
        [pdftotext, "-f", "1", "-l", str(max(1, pages)), "-layout", str(pdf_file), "-"],
        pdf_file.parent,
    )
    if result.returncode != 0:
        return None, f"pdftotext failed with exit code {result.returncode}."
    return result.output.strip(), None


def print_section(title: str, lines: list[str], limit: int = 20) -> None:
    print(f"\n{title}")
    if not lines:
        print("  None")
        return
    for line in lines[:limit]:
        print(f"  - {line}")
    if len(lines) > limit:
        print(f"  ... {len(lines) - limit} more")


def build_project(main_file: Path, args: argparse.Namespace) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    project_dir = main_file.parent
    pdflatex = shutil.which("pdflatex")

    if not pdflatex:
        warnings.append("pdflatex not found; skipped compilation.")
        return errors, warnings

    runs = [["pdflatex", "-interaction=nonstopmode", main_file.name]]
    if bibliography_needed(main_file):
        bibtex = shutil.which("bibtex")
        if bibtex:
            runs.append(["bibtex", main_file.stem])
            runs.append(["pdflatex", "-interaction=nonstopmode", main_file.name])
        else:
            warnings.append("bibtex not found; bibliography appears to be needed.")
    runs.append(["pdflatex", "-interaction=nonstopmode", main_file.name])

    for command in runs:
        result = run_command(command, project_dir)
        if args.verbose:
            print(f"\n$ {' '.join(command)}")
            print(result.output)
        if result.returncode != 0:
            errors.append(f"{' '.join(command)} exited with code {result.returncode}")
            tail = output_tail(result.output)
            if tail:
                errors.append(f"Last output: {tail}")
            if not args.keep_going:
                break

    return errors, warnings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Project directory or main .tex file.")
    parser.add_argument("--main", help="Main .tex file name when target is a directory.")
    parser.add_argument("--no-compile", action="store_true", help="Skip LaTeX/BibTeX and only run static QA checks.")
    parser.add_argument("--strict", action="store_true", help="Return non-zero for placeholders and warnings, not only errors.")
    parser.add_argument("--keep-going", action="store_true", help="Continue build steps after a failing command.")
    parser.add_argument("--text-pages", type=int, default=2, help="Number of initial PDF pages to inspect with pdftotext.")
    parser.add_argument("--verbose", action="store_true", help="Print command output.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        main_file = find_main_tex(Path(args.target), args.main)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    project_dir = main_file.parent
    pdf_file = main_file.with_suffix(".pdf")
    build_errors: list[str] = []
    build_warnings: list[str] = []

    print(f"Project: {project_dir}")
    print(f"Main TeX: {main_file.name}")

    if not args.no_compile:
        build_errors, build_warnings = build_project(main_file, args)

    log_errors, log_warnings = parse_log(main_file.with_suffix(".log"))
    placeholders = scan_placeholders(project_dir)
    first_pages, pdf_text_warning = inspect_pdf_text(pdf_file, args.text_pages) if not args.no_compile else (None, None)
    if pdf_text_warning:
        build_warnings.append(pdf_text_warning)

    all_errors = build_errors + log_errors
    all_warnings = build_warnings + log_warnings

    print_section("Errors", all_errors)
    print_section("Warnings", all_warnings)
    print_section("Placeholder findings", placeholders)

    if first_pages is not None:
        snippet = first_pages[:1200] if first_pages else "(empty text extraction)"
        print("\nFirst-page text")
        print(snippet)

    print("\nArtifacts")
    print(f"  PDF: {pdf_file if pdf_file.exists() else 'not created'}")
    print(f"  Log: {main_file.with_suffix('.log') if main_file.with_suffix('.log').exists() else 'not created'}")

    failed = bool(all_errors)
    if args.strict:
        failed = failed or bool(all_warnings) or bool(placeholders)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
