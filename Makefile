.PHONY: up down seed reseed reset logs ps

up:
	docker compose up -d --build

down:
	docker compose down -v

seed:
	@echo "Postgres seeds automatically on first boot via /docker-entrypoint-initdb.d/seed.sql."
	@echo "Run 'make reseed' to drop the volume and reseed from scratch."

reseed:
	docker compose down -v
	docker compose up -d --build

reset:
	./break reset

logs:
	docker compose logs --tail=50

ps:
	docker compose ps
