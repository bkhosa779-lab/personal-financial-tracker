
import datetime

from sqlalchemy import ForeignKey, String, UniqueConstraint, func 
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=func.now())

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String(255), index=False)
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=func.now())
    __table_args__ = (UniqueConstraint("user_id", "name"),)

class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    amount: Mapped[int] = mapped_column()
    date: Mapped[datetime.date] = mapped_column()
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=func.now())
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)

class Budget(Base):
    __tablename__ = "budgets"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users_id"))
    category_id: Mapped[int] = mapped_column(ForeignKey("categories_id"))
    month: Mapped[int] = mapped_column()
    year: Mapped[int] = mapped_column()
    limit_amount: Mapped[int] = mapped_column(String(255))
    
    __table_args__ = (
        UniqueConstraint("user_id", "category_id", "month", "year"),
    )
      