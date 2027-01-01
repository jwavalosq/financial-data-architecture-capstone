all:
	python3 scripts/run_all.py
fetch:
	python3 scripts/fetch_sources.py
build:
	python3 scripts/build_pipeline.py
	python3 scripts/expand_v2.py
	python3 scripts/run_all.py
