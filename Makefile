.PHONY: setup docker backend frontend test demo

setup:
	python -m pip install -e ./backend
	cd frontend && npm install

docker:
	docker compose up -d

backend:
	cd backend && uvicorn app.main:app --reload --port 8000

frontend:
	cd frontend && npm run dev

test:
	cd backend && pytest

demo:
	python data/scripts/generate_demo_case.py
