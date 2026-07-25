@echo off
title Instalacion - Creative Teams Optimizer
echo.
echo ==========================================
echo  Instalando Creative Teams Optimizer
echo ==========================================
echo.
python --version
if errorlevel 1 (
  echo.
  echo ERROR: Python no esta instalado o no esta agregado al PATH.
  echo Descargalo desde https://www.python.org/downloads/
  echo Durante la instalacion marca "Add Python to PATH".
  pause
  exit /b 1
)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo.
echo Instalacion terminada.
pause
