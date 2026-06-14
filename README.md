# Write Articles and Books

Skill de Codex para crear articulos, newsletters, guias, manuales y libros a partir de plantillas LaTeX de Quality Analytics.

## Que incluye

- `SKILL.md`: instrucciones de uso para Codex.
- `scripts/create_latex_project.py`: generador de proyectos LaTeX.
- `assets/templates/article/`: plantilla para articulo o newsletter.
- `assets/templates/book/`: plantilla para libro, guia, manual o curso.
- `references/template-guide.md`: referencia rapida de variables, comandos y detalles de las plantillas.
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
python .\scripts\create_latex_project.py article --title "Mi articulo" --output .\mi-articulo
```

Crear un libro, manual, guia o curso:

```powershell
python .\scripts\create_latex_project.py book --title "Mi libro" --output .\mi-libro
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
- `--force`: permite copiar dentro de una carpeta existente.

## Compilacion

Dentro del proyecto generado:

```powershell
pdflatex -interaction=nonstopmode nombre-del-archivo.tex
```

Para referencias cruzadas, ejecuta `pdflatex` dos veces. Si agregas bibliografia, usa `bibtex` entre corridas de LaTeX.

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
