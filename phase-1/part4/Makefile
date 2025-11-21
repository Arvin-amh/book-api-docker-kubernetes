.PHONY: build up down ps clean

build:
	docker compose build

up:
	docker compose up -d

down:
	docker compose down

ps:
	docker compose ps

clean:
	docker compose down -v --rmi all --remove-orphans