.PHONY: build test demo grafico serve assets check clean
export PATH := $(HOME)/go-toolchain/bin:$(HOME)/.cargo/bin:$(PATH)
build:
	./bin/ara1506 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1506 demo
grafico:
	./bin/ara1506 grafico assets/grafico.svg
serve:
	./bin/ara1506 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1506 grafico /tmp/ara1506-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1506-grafico-check.svg
	./bin/ara1506 demo > /dev/null
	./bin/ara1506 check exemplo/payslip.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
