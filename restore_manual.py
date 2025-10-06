#!/usr/bin/env python3
"""
Script para restauração manual dos dados da lista de presentes
Uso: python restore_manual.py
"""

import sys
import os

# Adicionar o diretório atual ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.csv_backup import csv_backup

def main():
    print("=== Restauração Manual da Lista de Presentes ===")
    print()
    
    # Verificar se os arquivos CSV existem
    if not os.path.exists(csv_backup.gifts_csv):
        print(f"❌ Arquivo {csv_backup.gifts_csv} não encontrado!")
        return 1
    
    if not os.path.exists(csv_backup.categories_csv):
        print(f"❌ Arquivo {csv_backup.categories_csv} não encontrado!")
        return 1
    
    print("Arquivos CSV encontrados:")
    print(f"  - {csv_backup.gifts_csv}")
    print(f"  - {csv_backup.categories_csv}")
    print()
    
    # Confirmar restauração
    resposta = input("⚠️  ATENÇÃO: Isso vai substituir todos os dados atuais! Continuar? (s/N): ")
    if resposta.lower() not in ['s', 'sim', 'y', 'yes']:
        print("Operação cancelada.")
        return 0
    
    # Fazer restauração
    print("Restaurando dados...")
    if csv_backup.restore_from_csv():
        print("✅ Restauração realizada com sucesso!")
        print("Os dados foram restaurados do CSV para o banco de dados.")
    else:
        print("❌ Erro ao restaurar dados!")
        return 1
    
    print()
    print("💡 Dica: A restauração automática acontece sempre")
    print("   que o servidor é iniciado (se os arquivos CSV existirem).")
    
    return 0

if __name__ == "__main__":
    exit(main())
