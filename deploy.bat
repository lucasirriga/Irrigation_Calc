@echo off
echo Iniciando deploy do Irrigation_Calc...

REM Verifica se python esta acessivel
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python nao encontrado! Por favor, verifique se esta no PATH.
    pause
    exit /b
)

REM Executa script de atualizacao de versao
echo Executando atualizacao de versao e empacotamento...
python deploy\update_version.py

if %errorlevel% neq 0 (
    echo Erro no script python. Abortando.
    pause
    exit /b
)

echo.
echo Arquivos preparados.
echo Lembre-se de configurar a URL correta no plugins.xml se for a primeira vez.
echo.
echo Executando comandos git...

git add .
git commit -m "Nova versao do plugin: Deploy automatico"
git push

echo.
echo Deploy finalizado!
pause
