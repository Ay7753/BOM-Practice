from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas, database
from .auth import get_db, check_manager_role

router = APIRouter(prefix="/api/category", tags=["Product Categories"])

@router.get("", response_model=List[schemas.CategoryOut], summary="List Categories")
def list_categories(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.ProductCategory).all()

@router.get("/{category_id}", response_model=schemas.CategoryOut, summary="Get Category")
def get_category(category_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    category = db.query(models.ProductCategory).filter(models.ProductCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.get("/item/{item_id}", response_model=List[schemas.CategoryOut], summary="List Categories By Item")
def list_categories_by_item(item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # Join ProductCategory with ItemCategoryMapping
    return db.query(models.ProductCategory).join(
        models.ItemCategoryMapping, 
        models.ProductCategory.id == models.ItemCategoryMapping.category_id
    ).filter(models.ItemCategoryMapping.item_id == item_id).all()


@router.post("/create", response_model=schemas.CategoryOut, summary="Add Category")
def create_category(
    cat_in: schemas.CategoryCreate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    existing = db.query(models.ProductCategory).filter(models.ProductCategory.name == cat_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    
    new_cat = models.ProductCategory(
        name=cat_in.name,
        description=cat_in.description
    )
    db.add(new_cat)
    db.commit()
    db.refresh(new_cat)
    return new_cat

@router.post("/update/{category_id}", response_model=schemas.CategoryOut, summary="Update Category Route")
def update_category(
    category_id: int,
    cat_in: schemas.CategoryUpdate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    db_cat = db.query(models.ProductCategory).filter(models.ProductCategory.id == category_id).first()
    if not db_cat:
        raise HTTPException(status_code=404, detail="Category not found")
    
    if cat_in.name is not None:
        db_cat.name = cat_in.name
    if cat_in.description is not None:
        db_cat.description = cat_in.description
        
    db.commit()
    db.refresh(db_cat)
    return db_cat

@router.post("/delete/{category_id}", summary="Delete Category Route")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    db_cat = db.query(models.ProductCategory).filter(models.ProductCategory.id == category_id).first()
    if not db_cat:
        raise HTTPException(status_code=404, detail="Category not found")
    
    db.query(models.ItemCategoryMapping).filter(models.ItemCategoryMapping.category_id == category_id).delete()
    
    db.delete(db_cat)
    db.commit()
    return {"message": "Category deleted successfully"}

