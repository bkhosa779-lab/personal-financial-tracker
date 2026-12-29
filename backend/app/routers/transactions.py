import datetime

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Transaction, User
from app.routers.category import get_owned_category
from app.schemas import TransactionCreate, TransactionRead

router = APIRouter(prefix="/api/transactions", tags=["transactions"])

def get_owned_transaction(transaction_id: int, user: User = Depends(get_current_user),
                          db: Session = Depends(get_db),):
        """Returns transaction if found and matches/belongs user or returns 404 if it does not exist."""
        transaction = db.scalar(select(Transaction).where(Transaction.id == transaction_id, Transaction.user_id == user.id)
                                )
        if transaction is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
        return transaction

@router.get("/{transaction_id}", response_model=TransactionRead)
def get_transaction(transaction: Transaction = Depends(get_owned_transaction)):
    return transaction

@router.put("/{transaction_id}", response_model=TransactionRead)
def update_transaction(transaction_id: int, transaction_in: TransactionCreate,
                        db: Session = Depends(get_db),
                        current_user: User = Depends(get_current_user)):
    transaction = get_owned_transaction(transaction_id, current_user, db)
    category_id = transaction_in.category_id
    get_owned_category(category_id, current_user, db)

    transaction.amount = transaction_in.amount
    transaction.category_id = category_id
    transaction.date = transaction_in.date
    transaction.description = transaction_in.description

    try:
        db.commit()
        db.refresh(transaction)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occured while updating the transaction")
    return transaction

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(transaction: Transaction = Depends(get_owned_transaction),
                       db: Session = Depends(get_db)):
    """Delete transaction if it belongs to logged user."""
    try:
        db.delete(transaction)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occured while deleting the transaction")

@router.get("", response_model=list[TransactionRead])
def list_transactions(
        month: int | None = Query(default=None, ge=1, le=12),
        year: int | None = Query(default=None, ge=1900, le=2100),
        category_id: int | None = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
):
    if month is not None and year is None:
          raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="month requires year.")
    
    """initialize the query first"""
    stmt = select(Transaction).where(Transaction.user_id == current_user.id)

    """applying date filter"""
    if month is not None and year is not None:
          start = datetime.date(year, month, 1)
          end = ( datetime.date(year + 1, 1, 1)
                if month == 12
                else datetime.date(year, month + 1, 1)
        )
          stmt = stmt.where(Transaction.date >= start, Transaction.date < end)
    elif year is not None:
          start = datetime.date(year, 1, 1)
          end = ( datetime.date(year + 1, 1, 1)
        )
          stmt = stmt.where(Transaction.date >= start, Transaction.date < end)

    """category filter"""      
    if category_id is not None:
           stmt = stmt.where(Transaction.category_id == category_id)

    stmt = stmt.order_by(
           Transaction.date.desc(), Transaction.id.desc()
    )
    return db.scalars(stmt).all()

@router.post("", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction(transaction_in: TransactionCreate, db: Session = Depends(get_db),
                     current_user: User = Depends(get_current_user)):
       """verify wherether category belongs to current user."""
       category = get_owned_category(transaction_in.category_id, current_user, db)

       """Create transaction and associate it with logged user."""
       transaction = Transaction(amount=transaction_in.amount, 
                                 category_id=transaction_in.category_id,
                                  user_id=current_user.id,
                                  date=transaction_in.date,
                                  description=transaction_in.description)
       """adding try/excpet incase of database error so we use rollback()"""
       try:
           db.add(transaction)
           db.commit()
           db.refresh(transaction)
       except SQLAlchemyError:
           db.rollback()
           raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occured while creating the transaction")
       return transaction