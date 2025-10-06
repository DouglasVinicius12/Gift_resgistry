from sqlalchemy.orm import Session
from app.db import SessionLocal, engine
from app.models.gift import Gift
from app.models.category import Category
from app.db import Base

# Criar as tabelas apenas se não existirem
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    
    # Categorias
    categories = [
        {"name": "Cozinha", "description": "Utensílios e acessórios para cozinha", "icon": "🍳"},
        {"name": "Sala", "description": "Decoração e móveis para sala", "icon": "🛋️"},
        {"name": "Quarto", "description": "Itens para quarto e dormitório", "icon": "🛏️"},
        {"name": "Banheiro", "description": "Acessórios e utensílios para banheiro", "icon": "🚿"},
        {"name": "Itens de Limpeza", "description": "Produtos e utensílios de limpeza", "icon": "🧽"}
    ]
    
    # Dados de exemplo para presentes organizados por categoria
    gifts_by_category = {
        "Cozinha": [
            {"name": "Jogo de Copo Canelado (borda dourada)"},
            {"name": "Jogo de Taça (borda dourada)"},
            {"name": "Jogo de Xícara (borda dourada)"},
            {"name": "Jogo de Talher Inox"},
            {"name": "Jogo de Faca"},
            {"name": "Tábua de Corte (vidro)"},
            {"name": "Pegadores (inox)"},
            {"name": "Kit de Colheres de Silicone"},
            {"name": "Travessa de Cerâmica"},
            {"name": "Travessa de Vidro"},
            {"name": "Travessas"},
            {"name": "Boleira Bambu"},
            {"name": "Saleiro/Açucareiro Bambu"},
            {"name": "Porta Tempero Bambu"},
            {"name": "Kit Sobremesa (borda dourada)"},
            {"name": "Jogo de Prato Branco Quadrado"},
            {"name": "Aparelho de Jantar"},
            {"name": "Potes Herméticos para Condimentos"},
            {"name": "Kit de Facas"},
            {"name": "Manteigueira"},
            {"name": "Fruteira Cesto"},
            {"name": "Porta Pão Bambu"},
            {"name": "Migalheira de bambu"},
            {"name": "Organizador de legumes/verduras"},
            {"name": "Porta tempero"},
            {"name": "Bowl de bambu/Inox"},
            {"name": "Porta frios bambu"},
            {"name": "Petisqueira bambu"},
            {"name": "Pote com tampa de bola (estilo bambu)"},
            {"name": "Chaleira cerâmica"},
            {"name": "Porta panela bambu"},
            {"name": "Kit utensílios"},
            {"name": "Jarra de suco com tampa bambu"}
        ],
        "Sala": [
            {"name": "Luminária de Mesa"},
            {"name": "Manta para sofá (marrom, Beje,branco)"},    
            {"name": "Almofadas para sofá"},
            {"name": "Vaso Decorativo"},
            {"name": "Tapete"},
            {"name": "Cortinas"}
        ],
        "Quarto": [
            {"name": "Jogo de Cama"},
            {"name": "Travesseiros"},
            {"name": "Abajur"},
            {"name": "Organizador de Roupas"},
        ],
        "Banheiro": [
            {"name": "Jogo de Toalhas"},
            {"name": "Saboneteira"},
            {"name": "Organizador de Banheiro"},
            {"name": "Kit Banheiro"}
        ],
        "Itens de Limpeza": [
            {"name": "Aspirador de Pó"},
            {"name": "Kit de Limpeza"},
            {"name": "Vassoura e Rodo"},
            {"name": "Balde"},
            {"name": "Luvas de Limpeza"},
            {"name": "Mop"},
            {"name": "Panos de prato (preto, branco, cinza, marrom)"},
            {"name": "Tapetes (preto, cinza, marrom)"},
            {"name": "Rodo de pia"},
            {"name": "Organizador de amaciante, sabão líquido"},
            {"name": "Kit escovas de limpeza"}
        ]
    }
    
    try:
        # Verificar se já existem dados
        existing_categories = db.query(Category).count()
        existing_gifts = db.query(Gift).count()
        
        if existing_categories > 0 or existing_gifts > 0:
            print(f"⚠️ ATENÇÃO: Já existem {existing_categories} categorias e {existing_gifts} presentes no banco!")
            print("Para preservar os dados existentes, não vou recriar os dados.")
            print("Se você quiser recriar os dados, delete o arquivo gifts.db primeiro.")
            return
        
        print("📝 Inicializando dados pela primeira vez...")
        
        # Criar categorias
        category_map = {}
        for cat_data in categories:
            category = Category(
                name=cat_data["name"],
                description=cat_data["description"],
                icon=cat_data["icon"]
            )
            db.add(category)
            db.flush()  # Para obter o ID
            category_map[cat_data["name"]] = category.id
        
        db.commit()
        print(f"✅ Criadas {len(categories)} categorias.")
        
        # Adicionar presentes por categoria
        total_gifts = 0
        for category_name, gifts in gifts_by_category.items():
            category_id = category_map[category_name]
            for gift_data in gifts:
                gift = Gift(
                    name=gift_data["name"],
                    category_id=category_id
                )
                db.add(gift)
                total_gifts += 1
        
        db.commit()
        print(f"✅ Adicionados {total_gifts} presentes organizados por categoria!")
        print("🎉 Dados inicializados com sucesso!")
        
    except Exception as e:
        print(f"Erro ao adicionar dados: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
