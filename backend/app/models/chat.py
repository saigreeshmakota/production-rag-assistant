from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.core.database import Base


class ChatMessage(Base):

    __tablename__ = "chat_messages"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    session_id = Column(String)

    role = Column(String)

    content = Column(String)