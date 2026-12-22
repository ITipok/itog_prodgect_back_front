from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.chat import ChatSession, Message


async def create_session(db: AsyncSession, user_id: int) -> ChatSession:
    chat = ChatSession(user_id=user_id)
    db.add(chat)
    await db.commit()
    await db.refresh(chat)
    return chat


async def save_pair(db: AsyncSession, session_id: int, text: str, reply: str) -> tuple[Message, Message]:
    question = Message(session_id=session_id, sender="user", text=text)
    answer = Message(session_id=session_id, sender="bot", text=reply)
    db.add_all([question, answer])
    await db.commit()  # одна транзакция: сохраняются оба или ни одного
    await db.refresh(question)
    await db.refresh(answer)
    return question, answer


async def get_history(db: AsyncSession, session_id: int) -> list[Message]:
    query = select(Message).where(Message.session_id == session_id).order_by(Message.id)
    return list(await db.scalars(query))
