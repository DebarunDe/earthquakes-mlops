install:
	pip install -r requirements.txt

lint:
	black --check .

format:
	black .

test:
	pytest tests/

run:
	python train.py
	uvicorn main:app --reload
	
all: install lint run