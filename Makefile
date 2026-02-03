POETRY = poetry
PYTHON = python

run: install
	${POETRY} run ${PYTHON} main.py config.txt

install:
	pip install poetry
	poetry init

clean:
	rm -rf */__pycache__ */*/__pycache__ .mypy_cache

lint:
	flake8 .
	mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict
