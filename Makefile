POETRY = poetry
PYTHON = python

run: install
	${POETRY} run ${PYTHON} main.py config.txt

install:
	pip install poetry
	${POETRY} install

clean:
	rm -rf */__pycache__ */*/__pycache__ .mypy_cache

lint:
	${POETRY} flake8 .
	${POETRY} mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	${POETRY} flake8 .
	${POETRY} mypy . --strict
