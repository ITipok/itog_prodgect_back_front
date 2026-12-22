from fastapi import APIRouter, HTTPException, Path

from app.api.deps import CurrentUserDep, SessionDep
from app.models.chat import ChatSession, Message, MessageIn, MessageOut, ReplyOut, SessionOut
from app.models.users import User
from app.repositories import chat as repo
from app.services.bot import get_bot_reply

router = APIRouter(prefix="/chat", tags=["chat"])


async def get_own_session(db: SessionDep, session_id: int, user: User) -> ChatSession:
    chat = await db.get(ChatSession, session_id)
    if not chat:
        raise HTTPException(404, "Сессия не найдена")
    if chat.user_id != user.id:
        raise HTTPException(403, "Это чужая сессия")
    return chat


@router.post("/session", response_model=SessionOut, status_code=201, summary="Новая сессия")
async def new_session(db: SessionDep, user: CurrentUserDep) -> ChatSession:
    return await repo.create_session(db, user.id)


@router.post("/message", response_model=ReplyOut, summary="Сообщение боту")
async def send_message(data: MessageIn, db: SessionDep, user: CurrentUserDep) -> dict[str, Message]:
    await get_own_session(db, data.session_id, user)
    question, answer = await repo.save_pair(db, data.session_id, data.text, get_bot_reply(data.text))
    return {"user_message": question, "bot_message": answer}


@router.get("/history/{session_id}", response_model=list[MessageOut], summary="История диалога")
async def history(db: SessionDep, user: CurrentUserDep, session_id: int = Path(gt=0)) -> list[Message]:
    await get_own_session(db, session_id, user)
    return await repo.get_history(db, session_id)
