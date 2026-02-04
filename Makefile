POETRY = poetry
PYTHON = python

run:
	${POETRY} run ${PYTHON} a_maze_ing.py config.txt || true

install:
	pip install poetry
	${POETRY} install

clean:
	rm -rf */__pycache__ */*/__pycache__ .mypy_cache __pycache__

lint:
	${POETRY} run flake8 .
	${POETRY} run mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	${POETRY} run flake8 .
	${POETRY} run mypy . --strict

build:
	${POETRY} build
