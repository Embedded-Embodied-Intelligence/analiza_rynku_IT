run:
	jupyter nbconvert --to notebook --execute --inplace analiza_rynku_it_2023_2026.ipynb

setup:
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

data:
	python scripts/download_data.py

check:
	python scripts/check_data.py

all: data check run

.PHONY: run setup data check all
