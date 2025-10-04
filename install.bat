@echo off
echo ========================================
echo   Instalacao - Lista de Presentes
echo ========================================
echo.
echo Verificando Python 3.11...
python --version
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale Python 3.11+ do site oficial:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)
echo.
echo Python encontrado! Verificando versao...
python -c "import sys; print('Versao:', sys.version); exit(0 if sys.version_info >= (3, 11) else 1)"
if %errorlevel% neq 0 (
    echo AVISO: Versao do Python inferior a 3.11
    echo Recomendamos atualizar para Python 3.11+
    echo.
    pause
)
echo.
echo Instalando dependencias...
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar dependencias!
    echo Verifique sua conexao com a internet.
    echo.
    pause
    exit /b 1
)
echo.
echo ========================================
echo   Instalacao concluida com sucesso!
echo ========================================
echo.
echo Para executar o projeto, use: run.bat
echo.
pause
