.PHONY: install dev test lint compose-up compose-down

install:
	python -m pip install -e ".[dev]"

dev:
	uvicorn building_intelligence.main:app --reload --app-dir src

test:
	pytest

lint:
	ruff check .

compose-up:
	docker compose up --build

compose-down:
	docker compose down

