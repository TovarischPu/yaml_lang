.PHONY: install test run

test:
	python3 -m pytest -q

run:
	python3 -m src.cli $(ARGS)
