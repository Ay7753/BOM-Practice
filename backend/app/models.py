from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    employee_id = Column(String)
    role = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

class ProductItem(Base):
    __tablename__ = "product_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    status = Column(Integer, default=1)

class ProductCategory(Base):
    __tablename__ = "product_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String, nullable=True)

class ItemCategoryMapping(Base):
    __tablename__ = "item_category_mappings"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, index=True)
    category_id = Column(Integer, index=True)


