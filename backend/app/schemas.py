from pydantic import BaseModel


# For change-password endpoint
class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str
from pydantic import BaseModel, EmailStr, constr
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr
    employee_id: Optional[str] = None
    role: Optional[str] = "worker"
class UserRegister(BaseModel):
    name: str
    employee_id: str
    email: EmailStr
    role: str

class UserCreate(UserBase):
    password: constr(min_length=6)


# For update endpoint
class UserUpdateRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[int] = None

class UserOut(UserBase):
    id: int
    class Config:
        from_attributes = True


# Product Item Schemas
class ProductItemBase(BaseModel):
    name: str

class ProductItemCreate(ProductItemBase):
    pass


class ProductItemUpdate(BaseModel):
    name: Optional[str] = None

class ProductItemOut(ProductItemBase):
    id: int
    class Config:
        from_attributes = True


# Category Schemas
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class CategoryOut(CategoryBase):
    id: int
    class Config:
        from_attributes = True

class ItemCategoryMappingOut(BaseModel):
    id: int
    item_id: int
    category_id: int
    class Config:
        from_attributes = True



