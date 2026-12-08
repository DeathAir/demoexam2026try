import enum
from datetime import datetime


from sqlalchemy import (
    BigInteger, String, Boolean, DateTime,
     func, Integer
)
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .notes import Notes

class UserRole(enum.Enum):
    user = "user"
    admin = "admin"

user_role_pg_enum = ENUM(
    UserRole,
    name='user_role_enum',
    create_type=True,
    validate_strings=True
)

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    login: Mapped[str] = mapped_column(String(55), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    role: Mapped[str] = mapped_column(
        user_role_pg_enum,
        nullable=False,
        default=UserRole.user,
        server_default="user"
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    failed_attempts: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now(), nullable=False
    )

    notes: Mapped[list["Notes"]] = relationship("Notes", back_populates="user", cascade="all, delete-orphan")