.PHONY: install dev dev-basic test lint compose-up compose-down db-check db-shell db-reset

install:
	python -m pip install -e ".[dev]"

dev:
	uvicorn building_intelligence.main:app --reload --app-dir src

dev-basic:
	uvicorn building_intelligence.main:app --app-dir src

test:
	pytest

lint:
	ruff check .

compose-up:
	docker compose up --build

compose-down:
	docker compose down

db-check:
	docker compose exec postgres sh -c 'pg_isready -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'

db-shell:
	docker compose exec postgres sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'

db-reset:
	docker compose down -v
	docker compose up postgres
