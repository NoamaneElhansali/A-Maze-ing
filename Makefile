VENV = venv
PYTHON = ${VENV}/bin/python

all:
	${PYTHON} main.py input_output/config.txt

install:
	python -m venv venv
	pip install -r requirements

clean: 
	rm -rf *.txt