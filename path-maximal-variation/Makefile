.PHONY: check full figures paper

check:
	python3 -B gaps.py
	python3 verify.py
	python3 crossing.py
	python3 examples.py
	python3 -B stability.py
	./verify.sh 14
	python3 integer-line/examples.py
	./verify-line.sh 12

full:
	python3 -B gaps.py | diff -u gaps-results.txt -
	python3 verify.py --limit 14 --trials 2000 | diff -u verification.txt -
	python3 crossing.py | diff -u crossing-results.txt -
	python3 examples.py | diff -u examples-results.txt -
	python3 -B stability.py | diff -u stability-results.txt -
	./verify.sh 18
	python3 integer-line/examples.py | diff -u integer-line/examples-results.txt -
	./verify-line.sh 14

figures:
	python3 figures/draw.py

paper:
	mkdir -p build
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
	cp build/paper.pdf paper.pdf
