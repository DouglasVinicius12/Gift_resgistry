#!/usr/bin/env python3
"""
Sistema de logs de auditoria para rastrear operações no banco de dados
"""

import logging
import json
from datetime import datetime
from pathlib import Path

# Configurar logging de auditoria
audit_logger = logging.getLogger('audit')
audit_logger.setLevel(logging.INFO)

# Criar handler para arquivo de auditoria
audit_handler = logging.FileHandler('audit.log', encoding='utf-8')
audit_handler.setLevel(logging.INFO)

# Formato do log
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
audit_handler.setFormatter(formatter)

# Adicionar handler ao logger
if not audit_logger.handlers:
    audit_logger.addHandler(audit_handler)

def log_gift_choice(gift_id: int, gift_name: str, chosen_by: str, success: bool):
    """Log quando um presente é escolhido"""
    action = "GIFT_CHOSEN" if success else "GIFT_CHOICE_FAILED"
    message = {
        "action": action,
        "gift_id": gift_id,
        "gift_name": gift_name,
        "chosen_by": chosen_by,
        "timestamp": datetime.now().isoformat(),
        "success": success
    }
    
    audit_logger.info(json.dumps(message, ensure_ascii=False))

def log_database_operation(operation: str, details: dict):
    """Log operações no banco de dados"""
    message = {
        "action": "DATABASE_OPERATION",
        "operation": operation,
        "details": details,
        "timestamp": datetime.now().isoformat()
    }
    
    audit_logger.info(json.dumps(message, ensure_ascii=False))

def log_system_event(event: str, details: dict = None):
    """Log eventos do sistema"""
    message = {
        "action": "SYSTEM_EVENT",
        "event": event,
        "details": details or {},
        "timestamp": datetime.now().isoformat()
    }
    
    audit_logger.info(json.dumps(message, ensure_ascii=False))

def get_recent_activity(hours: int = 24):
    """Retorna atividade recente dos logs"""
    try:
        log_file = Path('audit.log')
        if not log_file.exists():
            return []
        
        cutoff_time = datetime.now().timestamp() - (hours * 3600)
        activities = []
        
        with open(log_file, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    # Parse do log
                    parts = line.split(' - ', 2)
                    if len(parts) >= 3:
                        timestamp_str = parts[0]
                        level = parts[1]
                        message_str = parts[2]
                        
                        # Parse da mensagem JSON
                        message = json.loads(message_str)
                        activities.append({
                            'timestamp': timestamp_str,
                            'level': level,
                            'message': message
                        })
                except:
                    continue
        
        return activities
        
    except Exception as e:
        print(f"Erro ao ler logs: {e}")
        return []

if __name__ == "__main__":
    # Teste do sistema de auditoria
    log_system_event("AUDIT_SYSTEM_STARTED")
    log_gift_choice(1, "Teste Presente", "Usuario Teste", True)
    print("✅ Sistema de auditoria testado com sucesso!")
