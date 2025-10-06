from fastapi import APIRouter, Depends, Request, Form, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
import logging

from app.db import SessionLocal
from app.services import gift_services, category_services
from app.schemas.gift_schema import GiftUpdate
from app.audit_log import log_gift_choice, log_system_event

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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

@router.get("/api/gift/{gift_id}")
def get_gift_status(gift_id: int, db: Session = Depends(get_db)):
    """API para verificar o status de um presente"""
    from app.models.gift import Gift
    gift = db.query(Gift).filter(Gift.id == gift_id).first()
    if not gift:
        raise HTTPException(status_code=404, detail="Presente não encontrado")
    
    return {
        "id": gift.id,
        "name": gift.name,
        "is_chosen": gift.is_chosen,
        "chosen_by": gift.chosen_by
    }

@router.post("/choose/{gift_id}")
def choose_gift(gift_id: int, name: str = Form(...), db: Session = Depends(get_db)):
    try:
        logger.info(f"Tentando escolher presente {gift_id} para {name}")
        
        # Verificar se o presente existe e não foi escolhido
        from app.models.gift import Gift
        gift = db.query(Gift).filter(Gift.id == gift_id).first()
        
        if not gift:
            logger.error(f"Presente {gift_id} não encontrado")
            raise HTTPException(status_code=404, detail="Presente não encontrado")
        
        if gift.is_chosen:
            logger.warning(f"Presente {gift_id} já foi escolhido por {gift.chosen_by}")
            raise HTTPException(status_code=400, detail="Este presente já foi escolhido")
        
        # Escolher o presente
        result = gift_services.choose_gift(db, gift_id, GiftUpdate(chosen_by=name))
        
        if result:
            logger.info(f"Presente {gift_id} escolhido com sucesso por {name}")
            # Log de auditoria
            log_gift_choice(gift_id, gift.name, name, True)
            return RedirectResponse("/", status_code=303)
        else:
            logger.error(f"Falha ao escolher presente {gift_id}")
            # Log de auditoria para falha
            log_gift_choice(gift_id, gift.name, name, False)
            raise HTTPException(status_code=500, detail="Erro interno do servidor")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro inesperado ao escolher presente {gift_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Erro interno do servidor")