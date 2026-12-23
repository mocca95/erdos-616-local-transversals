.PHONY: all pdf check
all: check pdf

check:
	@mkdir -p build
	@python3 -B check_front.py > build/checks.txt
	@python3 -B check_exchange.py >> build/checks.txt
	@python3 -B check_finish.py >> build/checks.txt
	@diff -u checks.txt build/checks.txt
	@cat build/checks.txt

pdf:
	@mkdir -p build output/pdf
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex > build/first.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex > build/second.log
	@cp build/paper.pdf output/pdf/paper.pdf
