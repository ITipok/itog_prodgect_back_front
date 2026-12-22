from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import auth, chat
from app.core.logging import setup_logging
from app.core.middleware import setup_middleware

setup_logging()
app = FastAPI(title="Чат-бот поддержки", description="API поддержки интернет-магазина", version="1.0")
setup_middleware(app)
app.include_router(auth.router)
app.include_router(chat.router)
# фронтенд отдаётся тем же сервером, поэтому CORS не нужен; подключать последним
app.mount("/", StaticFiles(directory=Path(__file__).parent.parent / "static", html=True))
