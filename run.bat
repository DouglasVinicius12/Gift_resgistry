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
echo Criando backup do banco de dados...
python -m app.backup create
echo.
echo Inicializando dados de exemplo...
python -m app.seed_data
echo.
echo ========================================
echo   Servidor iniciado com sucesso!
echo ========================================
echo Acesse: http://localhost:8000
echo Para parar o servidor, pressione Ctrl+C
echo ========================================
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
