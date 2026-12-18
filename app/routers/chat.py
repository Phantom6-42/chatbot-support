from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas import SessionOut, MessageCreate, MessageOut
from app.models import Session as ChatSession, Message, User
from app.dependencies import get_db, get_current_user
from app.bot_logic import get_bot_response

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/session", response_model=SessionOut)
def create_session(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_session = ChatSession(user_id=current_user.id)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return new_session


@router.post("/message", response_model=MessageOut)
def send_message(
    msg: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == msg.session_id,
        ChatSession.user_id == current_user.id
    ).first()

    if not chat_session:
        raise HTTPException(status_code=404, detail="Session not found")

    user_message = Message(session_id=chat_session.id,
                           sender="user", text=msg.text)
    db.add(user_message)

    bot_text = get_bot_response(msg.text)
    bot_message = Message(session_id=chat_session.id,
                          sender="bot", text=bot_text)
    db.add(bot_message)

    db.commit()
    db.refresh(bot_message)
    return bot_message


@router.get("/history/{session_id}", response_model=List[MessageOut])
def get_history(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()

    if not chat_session:
        raise HTTPException(status_code=404, detail="Session not found")

    messages = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.created_at).all()

    return messages
