import csv
import os
from datetime import datetime
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.gift import Gift
from app.models.category import Category

class CSVBackupManager:
    def __init__(self):
        self.gifts_csv = "gifts_backup.csv"
        self.categories_csv = "categories_backup.csv"
    
    def backup_to_csv(self):
        """Faz backup do banco para CSV"""
        try:
            db = SessionLocal()
            
            # Backup dos presentes
            gifts = db.query(Gift).all()
            with open(self.gifts_csv, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['id', 'name', 'image', 'chosen_by', 'is_chosen', 'category_id']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for gift in gifts:
                    writer.writerow({
                        'id': gift.id,
                        'name': gift.name,
                        'image': gift.image or '',
                        'chosen_by': gift.chosen_by or '',
                        'is_chosen': gift.is_chosen,
                        'category_id': gift.category_id
                    })
            
            # Backup das categorias
            categories = db.query(Category).all()
            with open(self.categories_csv, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['id', 'name', 'description']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for category in categories:
                    writer.writerow({
                        'id': category.id,
                        'name': category.name,
                        'description': category.description or ''
                    })
            
            db.close()
            print(f"Backup realizado com sucesso em {datetime.now()}")
            return True
            
        except Exception as e:
            print(f"Erro ao fazer backup: {e}")
            return False
    
    def restore_from_csv(self):
        """Restaura dados do CSV para o banco"""
        try:
            db = SessionLocal()
            
            # Limpar tabelas existentes
            db.query(Gift).delete()
            db.query(Category).delete()
            db.commit()
            
            # Restaurar categorias primeiro
            if os.path.exists(self.categories_csv):
                with open(self.categories_csv, 'r', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        category = Category(
                            id=int(row['id']),
                            name=row['name'],
                            description=row['description'] if row['description'] else None
                        )
                        db.add(category)
                
                db.commit()
            
            # Restaurar presentes
            if os.path.exists(self.gifts_csv):
                with open(self.gifts_csv, 'r', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        gift = Gift(
                            id=int(row['id']),
                            name=row['name'],
                            image=row['image'] if row['image'] else None,
                            chosen_by=row['chosen_by'] if row['chosen_by'] else None,
                            is_chosen=row['is_chosen'].lower() == 'true',
                            category_id=int(row['category_id']) if row['category_id'] else None
                        )
                        db.add(gift)
                
                db.commit()
            
            db.close()
            print(f"Restauração realizada com sucesso em {datetime.now()}")
            return True
            
        except Exception as e:
            print(f"Erro ao restaurar: {e}")
            return False
    
    def auto_backup(self):
        """Faz backup automático sempre que há mudanças"""
        return self.backup_to_csv()
    
    def auto_restore(self):
        """Restaura automaticamente na inicialização se CSV existe"""
        if os.path.exists(self.gifts_csv) and os.path.exists(self.categories_csv):
            return self.restore_from_csv()
        return False

# Instância global
csv_backup = CSVBackupManager()
