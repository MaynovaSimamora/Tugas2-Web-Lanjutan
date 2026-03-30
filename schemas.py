from pydantic import BaseModel, ConfigDict
from typing import Optional

# --- Schemas untuk Item (Tugas Lama) ---
class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int
    model_config = ConfigDict(from_attributes=True) # Perbaikan warning Pydantic V2

# --- Schemas untuk User (Tugas Baru) ---
class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "user"

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str