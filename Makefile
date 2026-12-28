.PHONY: up smoke-test down logs

up:
	docker compose up --build -d --wait --wait-timeout 180

smoke-test:
	docker compose exec -T order python -u - < scripts/smoke_test.py

down:
	docker compose down

logs:
	docker compose logs -f
