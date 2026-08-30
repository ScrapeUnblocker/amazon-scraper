.PHONY: install lint format test run clean

install:
	pip install -e ".[dev]"

lint:
	ruff check src tests examples

format:
	ruff format src tests examples

test:
	pytest -q

run:
	python -m amazon_scraper.cli search "wireless headphones"

clean:
	rm -rf build dist *.egg-info .pytest_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
