from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from . import models, database, schemas
from .auth import router as auth_router, get_db, get_current_user, check_manager_role
from .database import engine

# ✅ Create DB tables
models.Base.metadata.create_all(bind=engine)

# ✅ Create FastAPI app
app = FastAPI()

# ✅ Add middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Items Logic
items_router = APIRouter(prefix="/api/items", tags=["Product Items"])

@items_router.get("", response_model=List[schemas.ProductItemOut], summary="List Items", description="Get all items.")
def list_items(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.ProductItem).filter(models.ProductItem.status != 0).all()

@items_router.get("/{item_id}", response_model=schemas.ProductItemOut, summary="Get Item", description="Get a single item by ID.")
def get_item(item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    item = db.query(models.ProductItem).filter(models.ProductItem.id == item_id, models.ProductItem.status != 0).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@items_router.post("/create", response_model=str, summary="Add Item", description="Create a new item.")
def create_item(
    item_in: schemas.ProductItemCreate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    new_item = models.ProductItem(name=item_in.name)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return "Item created successfully"

@items_router.post("/update/{item_id}", response_model=schemas.ProductItemOut)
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

# ✅ Categories Logic
category_router = APIRouter(prefix="/api/category", tags=["Product Categories"])

@category_router.get("", response_model=List[schemas.CategoryOut], summary="List Categories")
def list_categories(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.ProductCategory).all()

@category_router.get("/{category_id}", response_model=schemas.CategoryOut, summary="Get Category")
def get_category(category_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    category = db.query(models.ProductCategory).filter(models.ProductCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@category_router.get("/item/{item_id}", response_model=List[schemas.CategoryOut], summary="List Categories By Item")
def list_categories_by_item(item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.ProductCategory).join(
        models.ItemCategoryMapping, 
        models.ProductCategory.id == models.ItemCategoryMapping.category_id
    ).filter(models.ItemCategoryMapping.item_id == item_id).all()

@category_router.post("/create", response_model=schemas.CategoryOut, summary="Add Category")
def create_category(
    cat_in: schemas.CategoryCreate,
    db: Session = Depends(get_db),
    manager: models.User = Depends(check_manager_role)
):
    existing = db.query(models.ProductCategory).filter(models.ProductCategory.name == cat_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    new_cat = models.ProductCategory(name=cat_in.name, description=cat_in.description)
    db.add(new_cat)
    db.commit()
    db.refresh(new_cat)
    return new_cat

@category_router.post("/update/{category_id}", response_model=schemas.CategoryOut, summary="Update Category Route")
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

@category_router.post("/delete/{category_id}", summary="Delete Category Route")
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

# ✅ Include routers
app.include_router(auth_router)
app.include_router(items_router)
app.include_router(category_router)

# ✅ Run with uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)