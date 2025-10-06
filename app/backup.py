#!/usr/bin/env python3
"""
Sistema de backup automático para o banco de dados
"""

import os
import shutil
import sqlite3
from datetime import datetime
from pathlib import Path

def create_backup():
    """Cria um backup do banco de dados"""
    try:
        # Caminhos
        db_path = "gifts.db"
        backup_dir = "backups"
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{backup_dir}/gifts_backup_{timestamp}.db"
        
        # Criar diretório de backup se não existir
        Path(backup_dir).mkdir(exist_ok=True)
        
        # Verificar se o banco existe
        if not os.path.exists(db_path):
            print("❌ Banco de dados não encontrado!")
            return False
        
        # Criar backup
        shutil.copy2(db_path, backup_path)
        
        print(f"✅ Backup criado: {backup_path}")
        
        # Limpar backups antigos (manter apenas os últimos 10)
        cleanup_old_backups(backup_dir)
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return False

def cleanup_old_backups(backup_dir, keep_count=10):
    """Remove backups antigos, mantendo apenas os últimos N"""
    try:
        backup_files = []
        for file in os.listdir(backup_dir):
            if file.startswith("gifts_backup_") and file.endswith(".db"):
                file_path = os.path.join(backup_dir, file)
                backup_files.append((file_path, os.path.getmtime(file_path)))
        
        # Ordenar por data (mais recente primeiro)
        backup_files.sort(key=lambda x: x[1], reverse=True)
        
        # Remover arquivos antigos
        if len(backup_files) > keep_count:
            for file_path, _ in backup_files[keep_count:]:
                os.remove(file_path)
                print(f"🗑️ Backup antigo removido: {file_path}")
                
    except Exception as e:
        print(f"⚠️ Erro ao limpar backups antigos: {e}")

def restore_backup(backup_path):
    """Restaura um backup do banco de dados"""
    try:
        if not os.path.exists(backup_path):
            print(f"❌ Backup não encontrado: {backup_path}")
            return False
        
        # Fazer backup do banco atual antes de restaurar
        if os.path.exists("gifts.db"):
            create_backup()
        
        # Restaurar backup
        shutil.copy2(backup_path, "gifts.db")
        print(f"✅ Backup restaurado: {backup_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao restaurar backup: {e}")
        return False

def list_backups():
    """Lista todos os backups disponíveis"""
    try:
        backup_dir = "backups"
        if not os.path.exists(backup_dir):
            print("📁 Nenhum backup encontrado.")
            return []
        
        backups = []
        for file in os.listdir(backup_dir):
            if file.startswith("gifts_backup_") and file.endswith(".db"):
                file_path = os.path.join(backup_dir, file)
                size = os.path.getsize(file_path)
                mtime = os.path.getmtime(file_path)
                date_str = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
                backups.append((file, file_path, size, date_str))
        
        # Ordenar por data (mais recente primeiro)
        backups.sort(key=lambda x: x[3], reverse=True)
        
        print("📋 Backups disponíveis:")
        for file, path, size, date in backups:
            size_mb = size / (1024 * 1024)
            print(f"  📄 {file} ({size_mb:.2f} MB) - {date}")
        
        return backups
        
    except Exception as e:
        print(f"❌ Erro ao listar backups: {e}")
        return []

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "create":
            create_backup()
        elif command == "list":
            list_backups()
        elif command == "restore" and len(sys.argv) > 2:
            backup_file = sys.argv[2]
            restore_backup(f"backups/{backup_file}")
        else:
            print("Uso: python backup.py [create|list|restore <arquivo>]")
    else:
        print("🔄 Criando backup automático...")
        create_backup()
