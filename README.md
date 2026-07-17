# Foundations of Computer Science

An introductory textbook that develops a rigorous conceptual and practical foundation in computer science, from binary representation and programming to algorithms, systems, networks, security, artificial intelligence, human-computer interaction, and professional responsibility.

## Build

Requirements:

- `pdflatex`
- `bibtex`
- `makeindex`
- `latexmk`
- Poppler's `pdftocairo` for page rendering during visual QA
- Python 3.10 or newer with `matplotlib` for the reproducible complexity figure
- Node.js and GCC for the cross-language examples

Run:

```bash
make figures
make test
make pdf
make qa
```

The final PDF is written to `output/pdf/foundations-of-computer-science.pdf`.
Use `make render` to create page PNGs in `tmp/render/` for visual inspection. The
render is generated with Poppler's `pdftocairo` so the QA images are independent
of the LaTeX build intermediates.

## Structure

- `main.tex` is the document entry point.
- `bookstyle.sty` contains the shared design and teaching environments.
- `chapters/` contains one LaTeX source file per chapter.
- `code/` contains executable examples included by the chapters.
- `figures/` contains reproducible figure source and generated vector output.
- `references.bib` contains the bibliography.
- `qa/` contains code and source-integrity checks.

The source is intentionally modular: a chapter can be compiled as part of the complete book or edited independently after copying the shared preamble.

## Scope and date

The book was prepared as a stable introduction with technology-specific claims dated where they can change. The artificial-intelligence chapter describes core methods and limitations rather than attempting to catalogue rapidly changing products.
