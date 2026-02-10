# URL Shortener: Приложение для сокращений URL адресов

## Возможности

- ✅ Сокращение URL адресов
- ✅ Переменные окружения для конфигурации
- ✅ CORS middleware
- ✅ Health check endpoint
- ✅ Логирование

## Установка зависимостей

```bash
poetry install
```

## Конфигурация

Скопируйте `.env.example` в `.env` и настройте переменные:

```bash
cp .env.example .env
```

## Запуск

```bash
poetry run uvicorn app.main:app --reload
```

Или с кастомными настройками:

```bash
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Тестирование

```bash
poetry run pytest
```

## API Endpoints

### Основные
- `POST /shorten` - Создать короткую ссылку
- `GET /{code}` - Перенаправление по короткой ссылке

### Администрирование
- `GET /admin/health` - Health check

## Переменные окружения

- `DATABASE_URL` URL базы данных
- `BASE_URL` Базовый URL для коротких ссылок

## Улучшения

1. Использовать PostgreSQL вместо SQLite (обязательно)
2. Настроить CORS для конкретных доменов
3. Добавить middleware для rate limiting и прикрутить Redis
4. Настроить мониторинг и аллерты
5. Можно реализовать тг бота дополнительно, для удобства пользователей