.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara150 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara150 demo

grafico:
	./bin/ara150 grafico assets/grafico.svg

serve:
	./bin/ara150 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara150 grafico /tmp/ara150-grafico-check.svg
	diff assets/grafico.svg /tmp/ara150-grafico-check.svg
	./bin/ara150 demo > /dev/null
	./bin/ara150 rotina exemplo/perfil.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
