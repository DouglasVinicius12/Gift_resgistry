@echo off
echo ========================================
echo   Lista de Presentes - Cha de Casa Nova
echo ========================================
echo.
echo Verificando Python 3.11...
python --version
echo.
echo Instalando dependencias...
pip install -r requirements.txt
echo.
echo Inicializando dados de exemplo...
python -m app.seed_data
echo.
echo ========================================
echo   SISTEMA DE BACKUP AUTOMATICO ATIVO
echo ========================================
echo Os dados sao salvos automaticamente em CSV
echo sempre que alguem escolhe um presente.
echo Arquivos: gifts_backup.csv e categories_backup.csv
echo ========================================
echo.
echo ========================================
echo   Servidor iniciado com sucesso!
echo ========================================
echo Acesse: http://localhost:8000
echo Para parar o servidor, pressione Ctrl+C
echo ========================================
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
