#!/usr/bin/env python3
"""
Script para backup manual dos dados da lista de presentes
Uso: python backup_manual.py
"""

import sys
import os

# Adicionar o diretório atual ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.csv_backup import csv_backup

def main():
    print("=== Backup Manual da Lista de Presentes ===")
    print()
    
    # Fazer backup
    print("Fazendo backup dos dados...")
    if csv_backup.backup_to_csv():
        print("✅ Backup realizado com sucesso!")
        print(f"Arquivos criados:")
        print(f"  - {csv_backup.gifts_csv}")
        print(f"  - {csv_backup.categories_csv}")
    else:
        print("❌ Erro ao fazer backup!")
        return 1
    
    print()
    print("=== Informações do Backup ===")
    
    # Verificar tamanho dos arquivos
    if os.path.exists(csv_backup.gifts_csv):
        size = os.path.getsize(csv_backup.gifts_csv)
        print(f"Tamanho do arquivo de presentes: {size} bytes")
    
    if os.path.exists(csv_backup.categories_csv):
        size = os.path.getsize(csv_backup.categories_csv)
        print(f"Tamanho do arquivo de categorias: {size} bytes")
    
    print()
    print("💡 Dica: Os arquivos CSV são criados automaticamente")
    print("   sempre que alguém escolhe um presente!")
    
    return 0

if __name__ == "__main__":
    exit(main())
