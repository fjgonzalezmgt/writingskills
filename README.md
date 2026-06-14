# Write Articles and Books

Skill de Codex para crear articulos, newsletters, guias, manuales y libros a partir de plantillas LaTeX de Quality Analytics.

## Que incluye

- `SKILL.md`: instrucciones de uso para Codex.
- `scripts/create_latex_project.py`: generador de proyectos LaTeX.
- `scripts/build_latex_project.py`: compilador y verificador QA para proyectos LaTeX.
- `assets/templates/article/`: plantilla para articulo o newsletter.
- `assets/templates/book/`: plantilla para libro, guia, manual o curso.
- `references/template-guide.md`: referencia rapida de variables, comandos y detalles de las plantillas.
- `references/document-patterns.md`: patrones editoriales por tipo de entregable.
- `references/editorial-standards.md`: estandares de estilo, fuentes y convenciones bilingues.
- `references/latex-qa-checklist.md`: checklist de compilacion, placeholders y revision PDF.
- `agents/openai.yaml`: configuracion auxiliar para agentes.

## Instalacion en Windows

Desde PowerShell, en la raiz de este repositorio:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

El instalador copia la skill a:

```text
$HOME\.codex\skills\write-articles-books
```

Si tienes definido `CODEX_HOME`, usara:

```text
$env:CODEX_HOME\skills\write-articles-books
```

Si la skill ya existe, el instalador la reemplaza por completo.

## Uso del generador

Crear un articulo o newsletter:

```powershell
python .\scripts\create_latex_project.py article --title "Mi articulo" --output .\mi-articulo --audience "Profesionales de calidad" --description "Guia practica para..." --keywords "calidad, mejora continua"
```

Crear un libro, manual, guia o curso:

```powershell
python .\scripts\create_latex_project.py book --title "Mi libro" --output .\mi-libro --subtitle "Alcance y objetivo" --author "Nombre" --author-role "Rol" --brand "Quality Analytics"
```

Permitir escritura sobre una carpeta existente:

```powershell
python .\scripts\create_latex_project.py book --title "Mi guia" --output .\mi-guia --force
```

Opciones utiles:

- `--title`: titulo del documento.
- `--output`: carpeta destino del proyecto.
- `--slug`: nombre base del archivo `.tex` principal.
- `--subtitle`: subtitulo opcional.
- `--subject`: tema o asunto para metadatos PDF.
- `--author`: autor.
- `--audience`: publico objetivo para articulo/newsletter.
- `--description`: descripcion de portada o resumen ejecutivo del libro.
- `--keywords`: palabras clave separadas por comas.
- `--edition`: edicion del libro.
- `--author-role`: perfil o rol breve del autor.
- `--location`: ubicacion editorial.
- `--focus`: linea de enfoque del libro.
- `--brand`: marca, empresa o sello editorial.
- `--series`: serie o coleccion.
- `--label`: etiqueta de portada.
- `--copyright-year`: anio de copyright.
- `--language`: `es` o `en`.
- `--force`: permite copiar dentro de una carpeta existente.

## Compilacion

Dentro del proyecto generado:

```powershell
pdflatex -interaction=nonstopmode nombre-del-archivo.tex
```

Para referencias cruzadas, ejecuta `pdflatex` dos veces. Si agregas bibliografia, usa `bibtex` entre corridas de LaTeX.

Tambien puedes usar el verificador:

```powershell
python .\scripts\build_latex_project.py .\mi-libro
python .\scripts\build_latex_project.py .\mi-libro --strict
python .\scripts\build_latex_project.py .\mi-libro --no-compile
```

El verificador detecta el archivo principal, ejecuta LaTeX/BibTeX cuando estan disponibles, revisa el `.log`, busca placeholders y extrae texto de las primeras paginas del PDF si `pdftotext` esta instalado.

## Estructura recomendada de proyectos

Los proyectos generados incluyen una carpeta `figs/` para imagenes y figuras. Referencia imagenes con rutas relativas, por ejemplo:

```latex
\includegraphics{figs/mi_figura.png}
```

Para libros, el archivo principal controla metadatos, estilo y orden de capitulos. Los capitulos se ubican en `chapters/`.

## Notas

- Las plantillas estan pensadas para documentos tecnicos en espanol o ingles.
- Evita dejar marcadores como `[Tema clave]` en documentos finales.
- Si un titulo contiene caracteres especiales de LaTeX, el generador los escapa automaticamente en los metadatos principales.
