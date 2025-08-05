# Makefile

-include .env

export

.PHONY: build

PACKAGE_NAME = transparency_agent
DOCKER_IMG := $(PACKAGE_NAME):latest
DOCKER_JUPYTER_IMG := $(PACKAGE_NAME)_jupyter:latest

DOCKER_FILEPATH := docker/Dockerfile
DOCKER_JUPYTER_FILEPATH := docker/Dockerfile.jupyter
DOCKER_COMPOSE_FILEPATH := docker/docker-compose.yml

PORT ?= 8000

build:
	docker build -f $(DOCKER_FILEPATH) -t $(DOCKER_IMG) .

build-jupyter:
	docker build -f $(DOCKER_JUPYTER_FILEPATH) -t $(DOCKER_JUPYTER_IMG) .

start-jupyter: build-jupyter
	docker run $(DOCKER_ENV) -p 8888:8888 $(DOCKER_JUPYTER_IMG)

build-all: build build-jupyter

run-api: build
	docker run -it -p $(PORT):$(PORT) $(DOCKER_IMG)

up: build-all
	docker-compose -f $(DOCKER_COMPOSE_FILEPATH) up --build --force-recreate transparency-agent jupyter

down:
	docker-compose -f $(DOCKER_COMPOSE_FILEPATH) down

lock:
	uv lock --upgrade && uv sync