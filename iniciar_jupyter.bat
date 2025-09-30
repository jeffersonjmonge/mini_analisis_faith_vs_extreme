@echo off
title Análisis Competitivo - Jupyter Lab
color 0B

echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                    JUPYTER NOTEBOOKS                        ║
echo  ║                  Analisis Competitivo                       ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

echo [1/2] Activando entorno virtual...
call venv\Scripts\activate

echo [2/2] Iniciando Jupyter Lab...
echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                      JUPYTER INICIADO                       ║
echo  ║                                                              ║
echo  ║  Se abrira automaticamente en tu navegador                  ║
echo  ║  Notebooks disponibles:                                     ║
echo  ║     • 01_analisis_exploratorio.ipynb                        ║
echo  ║     • 02_analisis_predictivo.ipynb                          ║
echo  ║                                                              ║
echo  ║  Presiona Ctrl+C para detener Jupyter                       ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

jupyter lab

echo.
echo Jupyter detenido. Presiona cualquier tecla para salir...
pause >nul
