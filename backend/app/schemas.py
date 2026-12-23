import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)

class UserRead(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)

class CategoryCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)

class CategoryRead(BaseModel):
    id: int
    user_id: int
    name: str
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)

class TransactionCreate(BaseModel):
    category_id: int
    date: datetime.date
    amount: int

    @field_validator("amount")
    @classmethod
    def amount_must_not_be_zero(cls, value: int) -> int:
        if value == 0:
            raise ValueError("Amount must not be zero")
        return value
    description: str | None = Field(default=None, max_length=255)


class TransactionRead(BaseModel):
    id: int
    user_id: int
    category_id: int
    amount: int
    date: datetime.date
    description: str | None
    model_config = ConfigDict(from_attributes=True)

class BudgetCreate(BaseModel):
    month: int = Field(ge=1, le=12)
    year: int = Field(ge=1900, le=2100)
    limit_amount: int = Field(gt=0)
    category_id: int

class BudgetRead(BaseModel):
    id: int
    user_id: int
    category_id: int
    month: int
    year: int
    limit_amount: int
    model_config = ConfigDict(from_attributes=True)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"