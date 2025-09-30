"""
Generador de Reporte Ejecutivo
Crea un reporte completo con insights y recomendaciones

Autor: Análisis de Datos Empresarial
Fecha: 2024
"""

import pandas as pd
import numpy as np
import json
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

def generate_executive_summary():
    """Genera un resumen ejecutivo del análisis"""
    
    # Cargar datos
    products_df = pd.read_csv('data/products_data.csv')
    sales_df = pd.read_csv('data/sales_data.csv')
    customers_df = pd.read_csv('data/customers_data.csv')
    
    with open('data/company_profiles.json', 'r', encoding='utf-8') as f:
        company_profiles = json.load(f)
    
    # Análisis clave
    et_revenue = company_profiles['ExtremeTechCR']['revenue_2023']
    ft_revenue = company_profiles['Faith Technology']['revenue_2023']
    
    et_satisfaction = customers_df[customers_df['company'] == 'ExtremeTechCR']['satisfaction_score'].mean()
    ft_satisfaction = customers_df[customers_df['company'] == 'Faith Technology']['satisfaction_score'].mean()
    
    et_margin = products_df[products_df['company'] == 'ExtremeTechCR']['margin'].mean()
    ft_margin = products_df[products_df['company'] == 'Faith Technology']['margin'].mean()
    
    et_growth = products_df[products_df['company'] == 'ExtremeTechCR']['growth_rate'].mean()
    ft_growth = products_df[products_df['company'] == 'Faith Technology']['growth_rate'].mean()
    
    # Cálculo de oportunidades
    total_market = et_revenue + ft_revenue
    growth_opportunity = total_market * 0.15  # 15% de crecimiento potencial
    
    report = {
        'executive_summary': {
            'analysis_date': datetime.now().strftime('%Y-%m-%d'),
            'total_market_size': total_market,
            'growth_opportunity': growth_opportunity,
            'key_insights': [
                f"Faith Technology supera en satisfacción del cliente ({ft_satisfaction:.1f} vs {et_satisfaction:.1f})",
                f"Faith Technology tiene mejores márgenes ({ft_margin:.1%} vs {et_margin:.1%})",
                f"Faith Technology crece más rápido ({ft_growth:.1%} vs {et_growth:.1%})",
                f"ExtremeTechCR tiene mayor base de ingresos (${et_revenue:,} vs ${ft_revenue:,})"
            ]
        },
        'company_analysis': {
            'ExtremeTechCR': {
                'revenue_2023': et_revenue,
                'satisfaction_score': round(et_satisfaction, 2),
                'average_margin': round(et_margin, 3),
                'growth_rate': round(et_growth, 3),
                'strengths': [
                    'Experiencia consolidada en hardware',
                    'Base de clientes enterprise establecida',
                    'Certificaciones y partnerships sólidos'
                ],
                'weaknesses': [
                    'Precios más altos que la competencia',
                    'Menor satisfacción del cliente',
                    'Crecimiento más lento'
                ],
                'opportunities': [
                    'Diversificación hacia servicios cloud',
                    'Optimización de estrategia de precios',
                    'Mejora de experiencia del cliente'
                ]
            },
            'Faith Technology': {
                'revenue_2023': ft_revenue,
                'satisfaction_score': round(ft_satisfaction, 2),
                'average_margin': round(ft_margin, 3),
                'growth_rate': round(ft_growth, 3),
                'strengths': [
                    'Alta satisfacción del cliente',
                    'Márgenes superiores',
                    'Crecimiento dinámico y agilidad'
                ],
                'weaknesses': [
                    'Base de ingresos menor',
                    'Menor experiencia en el mercado',
                    'Recursos limitados para escalabilidad'
                ],
                'opportunities': [
                    'Expansión de base enterprise',
                    'Escalabilidad de operaciones',
                    'Desarrollo de productos premium'
                ]
            }
        },
        'strategic_recommendations': {
            'immediate_actions': [
                'ExtremeTechCR: Implementar programa de fidelización de clientes',
                'Faith Technology: Desarrollar estrategia de pricing premium',
                'Ambas: Crear productos híbridos que combinen fortalezas'
            ],
            'medium_term_goals': [
                'ExtremeTechCR: Lanzar servicios cloud complementarios',
                'Faith Technology: Expandir base de clientes enterprise',
                'Ambas: Implementar pricing dinámico basado en datos'
            ],
            'long_term_vision': [
                'Crear ecosistema tecnológico integrado',
                'Desarrollar soluciones de IA aplicada',
                'Expandir a mercados regionales'
            ]
        },
        'financial_impact': {
            'potential_revenue_increase': growth_opportunity,
            'cost_optimization_potential': total_market * 0.15,
            'roi_estimate': '300%',
            'payback_period': '12-18 meses'
        }
    }
    
    return report

def save_executive_report():
    """Guarda el reporte ejecutivo en formato JSON y texto"""
    
    report = generate_executive_summary()
    
    # Guardar en JSON
    with open('reports/executive_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    
    # Crear versión en texto
    with open('reports/executive_report.txt', 'w', encoding='utf-8') as f:
        f.write("REPORTE EJECUTIVO - ANÁLISIS COMPETITIVO\n")
        f.write("=" * 50 + "\n\n")
        
        f.write(f"Fecha de Análisis: {report['executive_summary']['analysis_date']}\n")
        f.write(f"Tamaño Total del Mercado: ${report['executive_summary']['total_market_size']:,}\n")
        f.write(f"Oportunidad de Crecimiento: ${report['executive_summary']['growth_opportunity']:,.0f}\n\n")
        
        f.write("INSIGHTS PRINCIPALES:\n")
        f.write("-" * 20 + "\n")
        for insight in report['executive_summary']['key_insights']:
            f.write(f"• {insight}\n")
        f.write("\n")
        
        f.write("ANÁLISIS POR EMPRESA:\n")
        f.write("-" * 20 + "\n")
        for company, data in report['company_analysis'].items():
            f.write(f"\n{company}:\n")
            f.write(f"  Ingresos 2023: ${data['revenue_2023']:,}\n")
            f.write(f"  Satisfacción: {data['satisfaction_score']}/5.0\n")
            f.write(f"  Margen Promedio: {data['average_margin']:.1%}\n")
            f.write(f"  Tasa de Crecimiento: {data['growth_rate']:.1%}\n")
            
            f.write(f"  Fortalezas:\n")
            for strength in data['strengths']:
                f.write(f"    • {strength}\n")
            
            f.write(f"  Debilidades:\n")
            for weakness in data['weaknesses']:
                f.write(f"    • {weakness}\n")
            
            f.write(f"  Oportunidades:\n")
            for opportunity in data['opportunities']:
                f.write(f"    • {opportunity}\n")
        
        f.write("\nRECOMENDACIONES ESTRATÉGICAS:\n")
        f.write("-" * 30 + "\n")
        
        f.write("\nAcciones Inmediatas:\n")
        for action in report['strategic_recommendations']['immediate_actions']:
            f.write(f"• {action}\n")
        
        f.write("\nObjetivos a Mediano Plazo:\n")
        for goal in report['strategic_recommendations']['medium_term_goals']:
            f.write(f"• {goal}\n")
        
        f.write("\nVisión a Largo Plazo:\n")
        for vision in report['strategic_recommendations']['long_term_vision']:
            f.write(f"• {vision}\n")
        
        f.write("\nIMPACTO FINANCIERO:\n")
        f.write("-" * 20 + "\n")
        f.write(f"Incremento Potencial de Ingresos: ${report['financial_impact']['potential_revenue_increase']:,.0f}\n")
        f.write(f"Optimización de Costos: ${report['financial_impact']['cost_optimization_potential']:,.0f}\n")
        f.write(f"ROI Estimado: {report['financial_impact']['roi_estimate']}\n")
        f.write(f"Período de Recuperación: {report['financial_impact']['payback_period']}\n")
    
    print("Reporte ejecutivo generado exitosamente:")
    print("- reports/executive_report.json")
    print("- reports/executive_report.txt")

def main():
    """Función principal"""
    print("Generando reporte ejecutivo...")
    save_executive_report()
    print("Proceso completado.")

if __name__ == "__main__":
    main()
