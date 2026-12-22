from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from pydantic import BaseModel, ConfigDict, Field
from app.models import Base

class ChatSession(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False)
    sender = Column(String(10), nullable=False)
    text = Column(String(1000), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

class SessionOut(BaseModel):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}

class MessageIn(BaseModel):
    session_id: int = Field(gt=0)
    text: str = Field(min_length=1, max_length=500)
    model_config = ConfigDict(str_strip_whitespace=True)

class MessageOut(BaseModel):
    id: int
    sender: str
    text: str
    created_at: datetime
    model_config = {"from_attributes": True}

class ReplyOut(BaseModel):
    user_message: MessageOut
    bot_message: MessageOut


