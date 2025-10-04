from fastapi import APIRouter, Depends, Request, Form
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.db import SessionLocal
from app.services import gift_services, category_services
from app.schemas.gift_schema import GiftUpdate

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    categories = category_services.list_categories_with_counts(db)
    return templates.TemplateResponse("home.html", {"request": request, "categories": categories})

@router.get("/categoria/{category_id}")
def category_gifts(request: Request, category_id: int, db: Session = Depends(get_db)):
    gifts = category_services.get_category_gifts(db, category_id)
    return templates.TemplateResponse("index.html", {"request": request, "gifts": gifts})

@router.post("/choose/{gift_id}")
def choose_gift(gift_id: int, name: str = Form(...), db: Session = Depends(get_db)):
    gift_services.choose_gift(db, gift_id, GiftUpdate(chosen_by=name))
    return RedirectResponse("/", status_code=303)