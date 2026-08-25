setup:
	python -m pip install --upgrade pip
	python -m pip install -e ".[dev]"

check:
	ruff check .
	mypy src
	pytest -q

test:
	pytest -q
