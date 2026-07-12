from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.core.time import utc_now


class CodeMemory(Base):
    __tablename__ = "code_memories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    language: Mapped[str] = mapped_column(String(80), nullable=False, default="Python")
    topic: Mapped[str] = mapped_column(String(120), nullable=False, index=True)

    code: Mapped[str] = mapped_column(Text, nullable=False)
    explanation: Mapped[str] = mapped_column(Text, nullable=False)
    tests: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)

    validated: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )
