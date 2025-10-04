from sqlalchemy.orm import Session
from app.repository import category_repository, gift_repository
from app.schemas.category_schema import CategoryCreate

def list_categories_with_counts(db: Session):
    categories = category_repository.get_all_categories(db)
    result = []
    
    for category in categories:
        # Contar presentes disponíveis (não escolhidos) nesta categoria
        available_gifts = gift_repository.get_available_by_category(db, category.id)
        category_dict = {
            "id": category.id,
            "name": category.name,
            "description": category.description,
            "icon": category.icon,
            "gifts_count": len(available_gifts)
        }
        result.append(category_dict)
    
    return result

def get_category_gifts(db: Session, category_id: int):
    return gift_repository.get_available_by_category(db, category_id)

def add_category(db: Session, category: CategoryCreate):
    return category_repository.create_category(db, category)
