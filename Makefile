# Makefile

-include .env

export

.PHONY: build

PACKAGE_NAME = transparency_agent
DOCKER_IMG := $(PACKAGE_NAME):latest

DOCKER_FILEPATH := docker/Dockerfile
DOCKER_COMPOSE_FILEPATH := docker/docker-compose.yml

PORT ?= 8000

build:
	docker build -f $(DOCKER_FILEPATH) -t $(DOCKER_IMG) .

run-api: build
	docker run -it -p $(PORT):$(PORT) $(DOCKER_IMG)

up: build
	docker-compose -f $(DOCKER_COMPOSE_FILEPATH) up

down:
	docker-compose -f $(DOCKER_COMPOSE_FILEPATH) down

lock:
	uv lock --upgrade && uv sync