from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


from app.models.chat import ChatSession, Message  # noqa: E402,F401
from app.models.users import User  # noqa: E402,F401
