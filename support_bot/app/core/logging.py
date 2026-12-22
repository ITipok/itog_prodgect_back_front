import sys

from loguru import logger


def setup_logging() -> None:
    logger.remove()
    logger.add(sys.stderr, level="INFO")
    logger.add("logs/app.log", level="INFO", rotation="10 MB", retention="7 days", encoding="utf-8")
