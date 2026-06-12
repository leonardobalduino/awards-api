.PHONY: install run test coverage lint format typecheck security safety docker-build docker-run

install:
	pip install -r requirements.txt

run:
	uvicorn src.main:app --reload

test:
	pytest tests/ -v --cov=src --cov-report=term-missing

coverage:
	pytest tests/ -v --cov=src --cov-report=term-missing --cov-fail-under=95

typecheck:
	mypy src/

bandit: typecheck
	bandit -r src/ -ll

safety:
	safety check -r requirements.txt --output text

security: typecheck bandit safety

precommit-install:
	pre-commit install

precommit-run:
	pre-commit run --all-files

lint: security
	flake8 src/ tests/
	black --check src/ tests/
	isort --check src/ tests/

format:
	black src/ tests/
	isort src/ tests/

docker-build:
	docker build -t awards-api .

docker-run:
	docker compose up --build

clean:
	rm -rf __pycache__ *.pyc *.pyo .pytest_cache .mypy_cache *.egg-info dist build htmlcov .coverage
