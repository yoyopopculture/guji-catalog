.PHONY: check build
check:
	python3 -m unittest discover -s tests
	python3 scripts/catalog.py
build: check
	python3 scripts/catalog.py --out dist
	python3 scripts/explorer.py
