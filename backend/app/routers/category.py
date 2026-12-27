from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models import Category, User
from app.schemas import LoginRequest, Token, UserCreate, UserRead
from app.security import create_access_token, hash_password, verify_password
from app.dependencies import get_current_user
from app.schemas import CategoryRead, CategoryCreate
from app.routers import health, auth

router = APIRouter(prefix="/api/categories", tags=["categories"])

@router.get("", response_model=list[CategoryRead])
def list_category(db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_user),):
    return db.scalars(
        select(Category).where(Category.user_id == current_user.id)
        .order_by(Category.created_at.desc())
    ).all()


def get_owned_category(category_id: int, user: User = Depends(get_current_user),
                       db: Session = Depends(get_db),
                       ):
    '''Returns Category if it exists and belongs to user or a 404 if it does not exist.'''
    category = db.scalar(
        select(Category).where(Category.id == category_id, Category.user_id == user.id)
    )
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category

@router.post("", response_model=CategoryCreate, status_code=status.HTTP_201_CREATED)
def create_category(category_in: CategoryCreate, db: Session = Depends(get_db),
                     current_user: User = Depends(get_current_user)):
    check_exsting = db.scalar(
        select(Category).where(Category.name == category_in.name, Category.user_id == current_user.id)
    )
    if check_exsting:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Category already exists")
    category = Category(name=category_in.name, user_id=current_user.id)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.get("/{category_id}", response_model=CategoryRead)
def get_category(category: Category = Depends(get_owned_category)):
    return category

@router.post("", response_model=CategoryRead)
def update_category(category_update: CategoryCreate, category: Category = Depends(get_owned_category),
                    db: Session = Depends(get_db)):
    check_existing = db.scalar(
        select(Category).where(Category.name == category_update.name, Category.user_id == category.user_id)
    )
    if check_existing and check_existing.id != category.id:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Category already exists")
    category.name = category_update.name
    db.commit()
    db.refresh(category)
    return category

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category:  Category = Depends(get_owned_category), db: Session = Depends(get_db)):
    db.delete(category)
    db.commit()
    return None
