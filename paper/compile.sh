#!/usr/bin/env bash
# Compile paper.tex into paper.pdf (pdflatex + bibtex).
set -euo pipefail
cd "$(dirname "$0")"

pdflatex -interaction=nonstopmode paper.tex
bibtex paper || echo "WARNING: bibtex reported problems — check paper.blg for details"
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex

echo "Done: paper.pdf"
