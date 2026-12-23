.PHONY: local dev test format

local:
	pip install -e .

dev:
	pip install -e ".[dev]"

test:
	pytest

format:
	black src tests
