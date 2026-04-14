# Office Workplaces Backend API

Бэкенд-сервис для системы бронирования рабочих мест в офисе 

## Стек

* **Web-фреймворк:** FastAPI
* **База Данных:** PostgreSQL
* **ORM:** SQLAlchemy 2.0
* **Dependency Injection:** Dishka

## Требования

Для запуска проекта локально вам понадобятся:
- Python 3.10 или выше
- [Poetry](https://python-poetry.org/)
- Docker и docker-compose

## Структура проекта

```text
src/
├── application/         # Бизнес-логика
├── domain/              # Доменные сущности
├── infrastructure/      # Реализации репозиториев
├── presentation/        # HTTP роуты
├── config.py            # Настройки конфигурации
└── main.py              # Точка входа
```

## Способы запуска

### 1. Запуск через Docker Compose 

```bash
# Сборка и запуск контейнеров в фоновом режиме
docker-compose up --build -d
```

Приложение будет доступно по адресу: http://localhost:8000
Документация Swagger: http://localhost:8000/docs

Остановить контейнеры:
```bash
docker-compose down
```

### 2. Локальный запуск

Если вы хотите запускать код локально для разработки:

1. **Поднимите базу данных PostgreSQL.** Вы можете использовать тот же `docker-compose`, но запустить только БД:
   ```bash
   docker-compose up -d db
   ```

2. **Установите зависимости через Poetry:**
   ```bash
   make install
   # или напрямую: poetry install
   ```

3. **Запустите сервер разработки:**
   ```bash
   make dev
   # или напрямую: poetry run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

Для запуска в production-режиме:
```bash
make run
```

## Аутентификация и Роли

Для работы с API необходимо зарегистрироваться и получить токен доступа.

1. **Регистрация:** `POST /register`
   * В теле запроса передаются: `username`, `password`, `name`, `role` (опционально, по умолчанию `employee`).
2. **Логин:** `POST /login` (OAuth2 form data)
   * В теле запроса передаются `username` и `password`. Возвращает `access_token`.

### Права доступа (RBAC)

* **Сотрудник (`employee`)** может только просматривать списки этажей и рабочих мест, но имеет права на создание и отмену своих бронирований.
* **Администратор (`admin`)** имеет полный доступ (CRUD) ко всем ресурсам, включая возможность редактировать этажи, места и отменять любые брони.

## Дополнительные команды Makefile

* `make lint` — запустить проверку кода с помощью линтеров.
* `make test` — запустить unit-тесты.
* `make build-docker` — собрать docker-образ локально.
* `make run-docker` — запустить собранный docker-контейнер.
