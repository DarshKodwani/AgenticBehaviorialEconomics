# A Measurement Framework for Agentic Behavioural Economics

LaTeX source for the paper. The main file is `paper.tex`; references live in `references.bib`.

This draft was brought into this monorepo from [`intro_agentic_behaviourial_economics`](https://github.com/DarshKodwani/intro_agentic_behaviourial_economics) so the paper lives alongside the experiments and blogs.

## Building the PDF

Requirements:

- A TeX distribution with `pdflatex` and `bibtex`. On macOS, either [MacTeX](https://www.tug.org/mactex/) (full, no extra steps) or [BasicTeX](https://www.tug.org/mactex/morepackages.html) (small).
- If using BasicTeX, install the one extra package the paper needs:

  ```sh
  sudo tlmgr install enumitem
  ```

Then compile:

```sh
./compile.sh
```

This runs the standard `pdflatex → bibtex → pdflatex ×2` sequence and produces `paper.pdf`.
