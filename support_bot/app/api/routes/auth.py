from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select

from app.api.deps import CurrentUserDep, SessionDep
from app.core.security import create_access_token
from app.models.users import Token, User, UserOut, UserRegister
from app.repositories.users import authenticate, create_user, get_user_by_username

router = APIRouter(tags=["auth"])


@router.post("/auth/register", response_model=UserOut, status_code=201, summary="Регистрация")
async def register(data: UserRegister, session: SessionDep) -> User:
    if await get_user_by_username(session, data.username):
        raise HTTPException(400, "Пользователь с таким именем уже существует")
    return await create_user(session, data.username, data.password)


@router.post("/auth/login", summary="Вход, выдаёт JWT")
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep) -> Token:
    user = await authenticate(session, form.username, form.password)
    if not user:
        raise HTTPException(401, "Неверный логин или пароль", {"WWW-Authenticate": "Bearer"})
    return Token(access_token=create_access_token(user.username))


@router.get("/users", response_model=list[UserOut], summary="Список пользователей (только админ)")
async def users(current: CurrentUserDep, session: SessionDep) -> list[User]:
    if not current.is_superuser:
        raise HTTPException(403, "Нужны права администратора")
    return list(await session.scalars(select(User)))
