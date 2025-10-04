@echo off
echo Iniciando servidor da Lista de Presentes...
echo.
echo Inicializando dados de exemplo...
python -m app.seed_data
echo.
echo Acesse: http://localhost:8000
echo Para parar o servidor, pressione Ctrl+C
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
