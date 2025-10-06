from pydantic import BaseModel
from typing import Optional

class GiftBase(BaseModel):
    name: str
    image: str
    category_id: int

class GiftCreate(GiftBase):
    pass

class GiftUpdate(BaseModel):
    chosen_by: str

class GiftResponse(GiftBase):
    id: int
    chosen_by: Optional[str] = None
    is_chosen: bool

    class Config:
        from_attributes = True