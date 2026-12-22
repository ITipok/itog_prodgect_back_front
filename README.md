# Чат-бот поддержки (FastAPI + HTML/CSS/JS)

## Запуск (Windows, Python 3.11+)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    alembic upgrade head
    python -m app.create_superuser
    uvicorn app.main:app --reload

Linux/macOS: вместо второй команды `source venv/bin/activate`.

- Сайт: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs (кнопка Authorize: admin / admin123)
- Тесты: `pytest -v`
- Логи: `logs/app.log`

## Примеры запросов (bash; в PowerShell используйте Swagger)
    curl -X POST http://127.0.0.1:8000/auth/register -H "Content-Type: application/json" -d '{"username":"ivan","password":"password123"}'
    curl -X POST http://127.0.0.1:8000/auth/login -d "username=ivan&password=password123"
    curl -X POST http://127.0.0.1:8000/chat/session -H "Authorization: Bearer TOKEN"
    curl -X POST http://127.0.0.1:8000/chat/message -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d '{"session_id":1,"text":"доставка"}'
    curl http://127.0.0.1:8000/chat/history/1 -H "Authorization: Bearer TOKEN"

## Структура
- app/api: эндпоинты и зависимости
- app/core: БД, безопасность, логи, middleware
- app/models: таблицы SQLAlchemy и схемы Pydantic
- app/repositories: запросы к БД
- app/services: логика бота
- app/tests: тесты pytest
- static: фронтенд (ES-модули)
- alembic: миграции
