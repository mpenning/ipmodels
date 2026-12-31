
cicd:
	rm -rf dist/*
	hatch build
	python -m twine upload dist/*
