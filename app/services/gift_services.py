from sqlalchemy.orm import Session
from app.repository import gift_repository
from app.schemas.gift_schema import GiftCreate, GiftUpdate

def list_gifts(db: Session):
    return gift_repository.get_available(db)

def add_gift(db: Session, gift: GiftCreate):
    return gift_repository.create_gift(db, gift)

def choose_gift(db: Session, gift_id: int, update: GiftUpdate):
    return gift_repository.choose_gift(db, gift_id, update)
