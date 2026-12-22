from time import perf_counter

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from loguru import logger


def setup_middleware(app: FastAPI) -> None:
    @app.middleware("http")
    async def log_requests(request: Request, call_next) -> Response:
        start = perf_counter()
        try:
            response = await call_next(request)
        except Exception:
            logger.exception(f"Ошибка: {request.method} {request.url.path}")
            return JSONResponse({"detail": "Внутренняя ошибка сервера"}, status_code=500)
        ms = (perf_counter() - start) * 1000
        level = "WARNING" if response.status_code >= 400 else "INFO"
        logger.log(level, f"{request.method} {request.url.path} {response.status_code} {ms:.1f} мс")
        return response
