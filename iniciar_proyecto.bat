@echo off
title Análisis Competitivo - Dashboard
color 0A

echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                    ANALISIS COMPETITIVO                     ║
echo  ║              ExtremeTechCR vs Faith Technology              ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

echo [1/3] Activando entorno virtual...
call venv\Scripts\activate

echo [2/3] Verificando instalación...
python -c "import pandas, numpy, matplotlib, seaborn, plotly, dash; print('[OK] Todas las librerías están instaladas')"

echo [3/3] Iniciando dashboard...
echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                      DASHBOARD INICIADO                     ║
echo  ║                                                              ║
echo  ║  Abre tu navegador en: http://localhost:8050                ║
echo  ║  Dashboard interactivo con 4 tabs principales               ║
echo  ║  Filtros dinamicos y visualizaciones en tiempo real         ║
echo  ║                                                              ║
echo  ║  Presiona Ctrl+C para detener el dashboard                  ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

python dashboard/app.py

echo.
echo Dashboard detenido. Presiona cualquier tecla para salir...
pause >nul
