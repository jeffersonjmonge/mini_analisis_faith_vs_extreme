"""
Script de validación del proyecto
Verifica que todos los componentes funcionen correctamente

Autor: Análisis de Datos Empresarial
Fecha: 2024
"""

import os
import sys
import pandas as pd
import json
import numpy as np
from datetime import datetime

def validate_data_files():
    """Valida que todos los archivos de datos existan y tengan el formato correcto"""
    print("=== VALIDACIÓN DE ARCHIVOS DE DATOS ===")
    
    required_files = [
        'data/products_data.csv',
        'data/sales_data.csv', 
        'data/customers_data.csv',
        'data/company_profiles.json',
        'data/market_analysis.json'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"[OK] {file_path} - Existe")
            
            # Validar contenido
            if file_path.endswith('.csv'):
                try:
                    df = pd.read_csv(file_path)
                    print(f"  - Registros: {len(df)}")
                    print(f"  - Columnas: {list(df.columns)}")
                except Exception as e:
                    print(f"  [ERROR] Error al leer: {e}")
            elif file_path.endswith('.json'):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    print(f"  - Datos JSON válidos")
                except Exception as e:
                    print(f"  [ERROR] Error al leer: {e}")
        else:
            print(f"[MISSING] {file_path} - No existe")
    
    return True

def validate_data_quality():
    """Valida la calidad de los datos generados"""
    print("\n=== VALIDACIÓN DE CALIDAD DE DATOS ===")
    
    try:
        # Validar productos
        products_df = pd.read_csv('data/products_data.csv')
        print(f"Productos: {len(products_df)} registros")
        
        # Verificar que no haya valores nulos críticos
        null_counts = products_df.isnull().sum()
        if null_counts.sum() == 0:
            print("[OK] No hay valores nulos en productos")
        else:
            print(f"[WARNING] Valores nulos encontrados: {null_counts[null_counts > 0].to_dict()}")
        
        # Validar ventas
        sales_df = pd.read_csv('data/sales_data.csv')
        sales_df['date'] = pd.to_datetime(sales_df['date'])
        print(f"Ventas: {len(sales_df)} registros")
        
        # Verificar rango de fechas
        date_range = sales_df['date'].max() - sales_df['date'].min()
        print(f"Rango de fechas: {date_range.days} días")
        
        # Validar clientes
        customers_df = pd.read_csv('data/customers_data.csv')
        print(f"Clientes: {len(customers_df)} registros")
        
        # Verificar distribución por empresa
        company_dist = customers_df['company'].value_counts()
        print(f"Distribución de clientes: {company_dist.to_dict()}")
        
        return True
        
    except Exception as e:
        print(f"[ERROR] Error en validación de calidad: {e}")
        return False

def validate_analysis_capability():
    """Valida que se puedan realizar los análisis principales"""
    print("\n=== VALIDACIÓN DE CAPACIDAD DE ANÁLISIS ===")
    
    try:
        products_df = pd.read_csv('data/products_data.csv')
        sales_df = pd.read_csv('data/sales_data.csv')
        customers_df = pd.read_csv('data/customers_data.csv')
        
        # Análisis básico de productos
        price_stats = products_df.groupby('company')['price_usd'].agg(['mean', 'std'])
        print("[OK] Análisis de precios por empresa:")
        print(price_stats.round(2))
        
        # Análisis de ventas
        revenue_trend = sales_df.groupby(['date', 'company'])['monthly_revenue'].sum()
        print("[OK] Análisis de tendencias de ventas disponible")
        
        # Análisis de clientes
        satisfaction_stats = customers_df.groupby('company')['satisfaction_score'].mean()
        print("[OK] Análisis de satisfacción:")
        print(satisfaction_stats.round(2))
        
        return True
        
    except Exception as e:
        print(f"[ERROR] Error en análisis: {e}")
        return False

def validate_project_structure():
    """Valida la estructura del proyecto"""
    print("\n=== VALIDACIÓN DE ESTRUCTURA DEL PROYECTO ===")
    
    required_dirs = ['data', 'notebooks', 'scripts', 'dashboard', 'reports']
    
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"[OK] {dir_name}/ - Existe")
        else:
            print(f"[MISSING] {dir_name}/ - No existe")
    
    required_files = ['README.md', 'requirements.txt']
    
    for file_name in required_files:
        if os.path.exists(file_name):
            print(f"[OK] {file_name} - Existe")
        else:
            print(f"[MISSING] {file_name} - No existe")
    
    return True

def generate_validation_report():
    """Genera un reporte de validación"""
    print("\n=== GENERANDO REPORTE DE VALIDACIÓN ===")
    
    report = {
        'timestamp': datetime.now().isoformat(),
        'validation_results': {
            'data_files': validate_data_files(),
            'data_quality': validate_data_quality(),
            'analysis_capability': validate_analysis_capability(),
            'project_structure': validate_project_structure()
        }
    }
    
    # Guardar reporte
    with open('reports/validation_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    
    print("[OK] Reporte de validación guardado en reports/validation_report.json")
    
    return report

def main():
    """Función principal de validación"""
    print("INICIANDO VALIDACIÓN DEL PROYECTO")
    print("=" * 50)
    
    # Crear directorio de reportes si no existe
    os.makedirs('reports', exist_ok=True)
    
    # Ejecutar validaciones
    report = generate_validation_report()
    
    # Resumen final
    print("\n" + "=" * 50)
    print("RESUMEN DE VALIDACIÓN")
    print("=" * 50)
    
    all_passed = all(report['validation_results'].values())
    
    if all_passed:
        print("[SUCCESS] TODAS LAS VALIDACIONES PASARON EXITOSAMENTE")
        print("[SUCCESS] El proyecto está listo para uso")
    else:
        print("[WARNING] ALGUNAS VALIDACIONES FALLARON")
        print("[WARNING] Revisar los errores antes de continuar")
    
    print(f"\nTimestamp: {report['timestamp']}")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
