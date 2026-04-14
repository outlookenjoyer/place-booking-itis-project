.PHONY: help install dev run build-docker run-docker test lint

# Значения по умолчанию
PORT ?= 8000
HOST ?= 0.0.0.0

help: ## Показать доступные команды
	@echo "Доступные команды:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Установить зависимости проекта через Poetry
	poetry install

dev: ## Запустить сервер разработки с автоперезагрузкой (uvicorn)
	poetry run uvicorn src.main:app --reload --host $(HOST) --port $(PORT)

run: ## Запустить сервер в production-режиме (без автоперезагрузки)
	poetry run uvicorn src.main:app --host $(HOST) --port $(PORT)

build-docker: ## Собрать Docker-образ
	docker build -t place-booking-backend .

run-docker: ## Запустить Docker-контейнер
	docker run --rm -p $(PORT):8000 --env-file .env place-booking-backend

test: ## Запустить тесты (если установлен pytest)
	poetry run pytest

lint: ## Запустить линтеры (если установлены ruff/flake8/black)
	poetry run ruff check src
	poetry run ruff format src --check
