.PHONY: install test lint run cli docker

install:
	pip install -e .[dev]

test:
	pytest -q

lint:
	ruff check .

run:
	streamlit run app.py

cli:
	python cli.py "Does remote work improve productivity?"

docker:
	docker build -t evidencetrail-agent .
