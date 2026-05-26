from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt
from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas, database
from .auth import SECRET_KEY, ALGORITHM, get_db

router = APIRouter(prefix="/api/items", tags=["Product Items"])
http_bearer = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(http_bearer), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        user = db.query(models.User).filter(models.User.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token user")
        return user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

def check_manager_role(user: models.User = Depends(get_current_user)):
    if user.role != "manager":
        raise HTTPException(status_code=403, detail="Manager access required")
    return user

@router.get("", response_model=List[schemas.ProductItemOut], summary="List Items", description="Get all items.")
def list_items(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.ProductItem).filter(models.ProductItem.status != 0).all()

@router.get("/{item_id}", response_model=schemas.ProductItemOut, summary="Get Item", description="Get a single item by ID.")
def get_item(item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    item = db.query(models.ProductItem).filter(models.ProductItem.id == item_id, models.ProductItem.status != 0).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/create", response_model=str, summary="Add Item", description="Create a new item.")
def create_item(
    item_in: schemas.ProductItemCreate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    new_item = models.ProductItem(
        name=item_in.name
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return "Item created successfully"


@router.post("/update/{item_id}", response_model=schemas.ProductItemOut)
def update_item(
    item_id: int,
    item_in: schemas.ProductItemUpdate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    db_item = db.query(models.ProductItem).filter(models.ProductItem.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    if item_in.name is not None:
        db_item.name = item_in.name
    
    db.commit()
    db.refresh(db_item)
    return db_item

