.PHONY: verify run selftest report test lint mutants sbom regen
# The project venv when it exists, else the interpreter on PATH (a cold clone, CI). `make test PYTHON=...` overrides.
PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
verify:
	bash scripts/verify.sh
run:
	bash scripts/run_all.sh
selftest:
	bash scripts/selftest.sh
report:
	.venv/bin/python -m ftlab.cli analyze
	.venv/bin/python -m ftlab.cli report
# Torch-free rebuild of results.json, the README result blocks and the training curve from the committed receipts.
regen:
	$(PYTHON) scripts/regen.py
test:
	$(PYTHON) -m pytest
lint:
	.venv/bin/ruff check src tests
	.venv/bin/mypy
mutants:
	python3 -P scripts/mutants.py
sbom:
	python3 -P scripts/sbom_stdlib.py --input requirements.freeze.txt --out SBOM.cdx.json --name finetune-vs-rag-lab
