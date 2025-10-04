from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class Gift(Base):
    __tablename__ = "gifts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    image = Column(String, nullable=True)  # caminho da imagem em static/images
    chosen_by = Column(String, nullable=True)
    is_chosen = Column(Boolean, default=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    
    # Relacionamento com categoria
    category = relationship("Category", back_populates="gifts")