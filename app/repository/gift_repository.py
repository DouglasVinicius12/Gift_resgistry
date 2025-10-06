from sqlalchemy.orm import Session
from app.models.gift import Gift
from app.schemas.gift_schema import GiftCreate, GiftUpdate
from app.csv_backup import csv_backup

def get_all(db: Session):
    return db.query(Gift).all()

def get_available(db: Session):
    return db.query(Gift).filter(Gift.is_chosen == False).all()

def get_available_by_category(db: Session, category_id: int):
    return db.query(Gift).filter(
        Gift.is_chosen == False,
        Gift.category_id == category_id
    ).all()

def create_gift(db: Session, gift: GiftCreate):
    db_gift = Gift(name=gift.name, image=gift.image, category_id=gift.category_id)
    db.add(db_gift)
    db.commit()
    db.refresh(db_gift)
    return db_gift

def choose_gift(db: Session, gift_id: int, update: GiftUpdate):
    try:
        gift = db.query(Gift).filter(Gift.id == gift_id).first()
        if gift and not gift.is_chosen:
            gift.chosen_by = update.chosen_by
            gift.is_chosen = True
            db.commit()
            db.refresh(gift)
            
            # Fazer backup automático após escolha
            csv_backup.auto_backup()
            
            return True
        return False
    except Exception as e:
        db.rollback()
        raise e