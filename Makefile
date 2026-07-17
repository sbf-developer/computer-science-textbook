PROJECT=foundations-of-computer-science
PDF=output/pdf/$(PROJECT).pdf

.PHONY: all figures test pdf render qa clean

all: figures test pdf qa

figures:
	mkdir -p tmp/mpl
	MPLCONFIGDIR=tmp/mpl python3 figures/complexity_plot.py

test:
	python3 qa/test_code_examples.py
	python3 qa/check_math.py

pdf: figures
	mkdir -p output/pdf tmp/pdfs
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=tmp/pdfs main.tex
	cp tmp/pdfs/main.pdf $(PDF)

render: pdf
	mkdir -p tmp/render
	find tmp/render -maxdepth 1 -type f -name 'page-*.png' -delete
	pdftocairo -png -r 100 $(PDF) tmp/render/page
	python3 qa/check_render.py $(PDF)

qa: pdf
	python3 qa/check_source.py
	python3 qa/check_pdf.py $(PDF)

clean:
	latexmk -C -outdir=tmp/pdfs main.tex || true
	rm -f $(PDF) figures/complexity_plot.pdf
	find tmp/render -maxdepth 1 -type f -name 'page-*.png' -delete
