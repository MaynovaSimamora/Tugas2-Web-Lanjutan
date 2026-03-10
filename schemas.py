from pydantic import BaseModel
from typing import Optional

# Schema dasar
class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None

# Schema untuk membuat item baru
class ItemCreate(ItemBase):
    pass

# Schema untuk response (output) yang divalidasi 
class ItemResponse(ItemBase):
    id: int

    class Config:
        from_attributes = True 