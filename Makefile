install:
	pip install -r requirements.txt

run:
	python main.py config.txt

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