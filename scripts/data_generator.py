"""
Generador de datos sintéticos para análisis competitivo
Basado en patrones reales de empresas tecnológicas costarricenses

Este script genera datos realistas para el análisis, ya que obtener datos
reales de las empresas puede ser complicado. Los datos están basados en
patrones típicos del mercado tecnológico costarricense.

Autor: Jefferson Jimenez
Fecha: 2024
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import json

class TechDataGenerator:
    """
    Generador de datos sintéticos realistas para análisis competitivo
    """
    
    def __init__(self):
        self.setup_seed()
        
    def setup_seed(self):
        """Configura semillas para reproducibilidad"""
        np.random.seed(42)
        random.seed(42)
    
    def generate_company_data(self):
        """
        Genera datos de las empresas basados en patrones reales
        Nota: Estos datos son sintéticos pero están basados en patrones
        típicos del mercado tecnológico costarricense
        """
        
        # Datos de ExtremeTechCR (empresa más establecida)
        extremetech_data = {
            'company_name': 'ExtremeTechCR',
            'founded_year': 2015,
            'employees': 45,
            'revenue_2023': 2800000,  # USD
            'market_share': 0.35,
            'customer_satisfaction': 4.2,
            'social_media_followers': 12500,
            'website_traffic_monthly': 45000,
            'specialization': 'Hardware y Soluciones Empresariales',
            'target_market': 'Empresas medianas y grandes',
            'price_strategy': 'Premium',
            'geographic_coverage': 'Nacional',
            'certifications': ['ISO 9001', 'Microsoft Partner', 'Cisco Partner'],
            'key_products': [
                'Servidores Dell PowerEdge',
                'Equipos de Red Cisco',
                'Soluciones de Seguridad',
                'Software Empresarial',
                'Servicios de Consultoría IT'
            ]
        }
        
        # Datos de Faith Technology (empresa más nueva y ágil)
        faith_data = {
            'company_name': 'Faith Technology',
            'founded_year': 2019,
            'employees': 28,
            'revenue_2023': 1800000,  # USD
            'market_share': 0.22,
            'customer_satisfaction': 4.5,
            'social_media_followers': 8900,
            'website_traffic_monthly': 32000,
            'specialization': 'Software y Soluciones Digitales',
            'target_market': 'PYMES y Startups',
            'price_strategy': 'Competitive',
            'geographic_coverage': 'Nacional con expansión regional',
            'certifications': ['ISO 27001', 'AWS Partner', 'Google Cloud Partner'],
            'key_products': [
                'Desarrollo de Software a Medida',
                'Soluciones Cloud',
                'Aplicaciones Móviles',
                'E-commerce',
                'Marketing Digital'
            ]
        }
        
        return extremetech_data, faith_data
    
    def generate_products_data(self):
        """
        Genera datos de productos/servicios de ambas empresas
        """
        products = []
        
        # Productos de ExtremeTechCR
        extremetech_products = [
            {'name': 'Servidor Dell PowerEdge R750', 'category': 'Hardware', 'price': 8500, 'margin': 0.25, 'demand': 'Alto'},
            {'name': 'Switch Cisco Catalyst 2960', 'category': 'Redes', 'price': 1200, 'margin': 0.30, 'demand': 'Alto'},
            {'name': 'Firewall Fortinet FortiGate', 'category': 'Seguridad', 'price': 3500, 'margin': 0.28, 'demand': 'Medio'},
            {'name': 'Licencias Microsoft Office 365', 'category': 'Software', 'price': 15, 'margin': 0.20, 'demand': 'Alto'},
            {'name': 'Servicio de Consultoría IT', 'category': 'Servicios', 'price': 120, 'margin': 0.60, 'demand': 'Medio'},
            {'name': 'Workstation Dell Precision', 'category': 'Hardware', 'price': 4500, 'margin': 0.22, 'demand': 'Medio'},
            {'name': 'Router Cisco ISR 4331', 'category': 'Redes', 'price': 2800, 'margin': 0.32, 'demand': 'Bajo'},
            {'name': 'Antivirus Enterprise', 'category': 'Seguridad', 'price': 45, 'margin': 0.35, 'demand': 'Alto'},
            {'name': 'Backup y Recuperación', 'category': 'Servicios', 'price': 200, 'margin': 0.55, 'demand': 'Medio'},
            {'name': 'Monitor 4K Dell UltraSharp', 'category': 'Hardware', 'price': 800, 'margin': 0.18, 'demand': 'Bajo'}
        ]
        
        # Productos de Faith Technology
        faith_products = [
            {'name': 'Desarrollo App Móvil', 'category': 'Software', 'price': 15000, 'margin': 0.45, 'demand': 'Alto'},
            {'name': 'Sistema E-commerce', 'category': 'Software', 'price': 8000, 'margin': 0.50, 'demand': 'Alto'},
            {'name': 'Migración a Cloud AWS', 'category': 'Servicios', 'price': 5000, 'margin': 0.40, 'demand': 'Medio'},
            {'name': 'Marketing Digital', 'category': 'Servicios', 'price': 2000, 'margin': 0.35, 'demand': 'Alto'},
            {'name': 'Sistema CRM Personalizado', 'category': 'Software', 'price': 12000, 'margin': 0.48, 'demand': 'Medio'},
            {'name': 'Automatización de Procesos', 'category': 'Software', 'price': 10000, 'margin': 0.42, 'demand': 'Medio'},
            {'name': 'Consultoría Digital', 'category': 'Servicios', 'price': 150, 'margin': 0.65, 'demand': 'Bajo'},
            {'name': 'Integración de APIs', 'category': 'Servicios', 'price': 3000, 'margin': 0.38, 'demand': 'Medio'},
            {'name': 'Análisis de Datos', 'category': 'Servicios', 'price': 4000, 'margin': 0.45, 'demand': 'Alto'},
            {'name': 'Soporte Técnico 24/7', 'category': 'Servicios', 'price': 500, 'margin': 0.30, 'demand': 'Alto'}
        ]
        
        # Agregar productos de ExtremeTechCR
        for product in extremetech_products:
            products.append({
                'company': 'ExtremeTechCR',
                'product_name': product['name'],
                'category': product['category'],
                'price_usd': product['price'],
                'margin': product['margin'],
                'demand_level': product['demand'],
                'revenue_2023': product['price'] * np.random.randint(50, 200),
                'growth_rate': np.random.uniform(0.05, 0.25),
                'customer_rating': np.random.uniform(3.8, 4.6)
            })
        
        # Agregar productos de Faith Technology
        for product in faith_products:
            products.append({
                'company': 'Faith Technology',
                'product_name': product['name'],
                'category': product['category'],
                'price_usd': product['price'],
                'margin': product['margin'],
                'demand_level': product['demand'],
                'revenue_2023': product['price'] * np.random.randint(20, 100),
                'growth_rate': np.random.uniform(0.15, 0.40),
                'customer_rating': np.random.uniform(4.0, 4.8)
            })
        
        return pd.DataFrame(products)
    
    def generate_sales_data(self):
        """
        Genera datos de ventas históricas
        """
        sales_data = []
        
        # Generar datos para los últimos 24 meses
        start_date = datetime.now() - timedelta(days=730)
        
        for month in range(24):
            current_date = start_date + timedelta(days=30 * month)
            
            # ExtremeTechCR - ventas más estables
            extremetech_sales = {
                'date': current_date,
                'company': 'ExtremeTechCR',
                'monthly_revenue': np.random.normal(230000, 30000),
                'units_sold': np.random.randint(150, 300),
                'new_customers': np.random.randint(8, 20),
                'customer_retention': np.random.uniform(0.85, 0.92),
                'avg_deal_size': np.random.uniform(3500, 5500),
                'sales_team_size': 12,
                'marketing_spend': np.random.uniform(15000, 25000)
            }
            
            # Faith Technology - crecimiento más dinámico
            growth_factor = 1 + (month * 0.02)  # Crecimiento del 2% mensual
            faith_sales = {
                'date': current_date,
                'company': 'Faith Technology',
                'monthly_revenue': np.random.normal(150000 * growth_factor, 20000),
                'units_sold': np.random.randint(80, 180),
                'new_customers': np.random.randint(12, 30),
                'customer_retention': np.random.uniform(0.88, 0.95),
                'avg_deal_size': np.random.uniform(2500, 4500),
                'sales_team_size': 8,
                'marketing_spend': np.random.uniform(12000, 20000)
            }
            
            sales_data.extend([extremetech_sales, faith_sales])
        
        return pd.DataFrame(sales_data)
    
    def generate_customer_data(self):
        """
        Genera datos de clientes y satisfacción
        """
        customer_data = []
        
        # Clientes de ExtremeTechCR
        for i in range(200):
            customer_data.append({
                'customer_id': f'ET_{i+1:04d}',
                'company': 'ExtremeTechCR',
                'customer_type': np.random.choice(['Enterprise', 'SMB', 'Government'], p=[0.4, 0.5, 0.1]),
                'industry': np.random.choice(['Manufacturing', 'Finance', 'Healthcare', 'Education', 'Retail'], 
                                          p=[0.25, 0.2, 0.15, 0.2, 0.2]),
                'annual_revenue': np.random.uniform(100000, 2000000),
                'satisfaction_score': np.random.uniform(3.5, 4.5),
                'years_as_customer': np.random.randint(1, 8),
                'products_purchased': np.random.randint(1, 5),
                'support_tickets': np.random.poisson(3),
                'churn_risk': np.random.choice(['Low', 'Medium', 'High'], p=[0.6, 0.3, 0.1])
            })
        
        # Clientes de Faith Technology
        for i in range(150):
            customer_data.append({
                'customer_id': f'FT_{i+1:04d}',
                'company': 'Faith Technology',
                'customer_type': np.random.choice(['Startup', 'SMB', 'Enterprise'], p=[0.3, 0.6, 0.1]),
                'industry': np.random.choice(['Technology', 'E-commerce', 'Services', 'Education', 'Healthcare'], 
                                          p=[0.3, 0.25, 0.2, 0.15, 0.1]),
                'annual_revenue': np.random.uniform(50000, 1500000),
                'satisfaction_score': np.random.uniform(4.0, 4.8),
                'years_as_customer': np.random.randint(1, 5),
                'products_purchased': np.random.randint(1, 4),
                'support_tickets': np.random.poisson(2),
                'churn_risk': np.random.choice(['Low', 'Medium', 'High'], p=[0.7, 0.25, 0.05])
            })
        
        return pd.DataFrame(customer_data)
    
    def generate_market_data(self):
        """
        Genera datos del mercado y competencia
        """
        market_data = {
            'total_market_size_2023': 15000000,  # USD
            'market_growth_rate': 0.12,
            'key_trends': [
                'Adopción acelerada de soluciones cloud',
                'Demanda creciente de ciberseguridad',
                'Automatización de procesos empresariales',
                'Transformación digital en PYMES',
                'Inteligencia artificial aplicada'
            ],
            'competitive_landscape': {
                'ExtremeTechCR': {
                    'strengths': ['Experiencia en hardware', 'Relaciones B2B sólidas', 'Certificaciones'],
                    'weaknesses': ['Precios altos', 'Innovación limitada', 'Dependencia de proveedores'],
                    'opportunities': ['Expansión regional', 'Servicios cloud', 'Consultoría digital'],
                    'threats': ['Competencia de precios', 'Cambio tecnológico', 'Nuevos entrantes']
                },
                'Faith Technology': {
                    'strengths': ['Innovación tecnológica', 'Precios competitivos', 'Agilidad'],
                    'weaknesses': ['Menor experiencia', 'Recursos limitados', 'Marca menos conocida'],
                    'opportunities': ['Crecimiento del mercado', 'Partnerships', 'Expansión de servicios'],
                    'threats': ['Competencia establecida', 'Escalabilidad', 'Retención de talento']
                }
            }
        }
        
        return market_data
    
    def save_all_data(self):
        """
        Genera y guarda todos los datasets
        """
        print("Generando datos sintéticos para análisis competitivo...")
        
        # Generar datos de empresas
        extremetech_data, faith_data = self.generate_company_data()
        
        # Guardar datos de empresas
        with open('data/company_profiles.json', 'w', encoding='utf-8') as f:
            json.dump({
                'ExtremeTechCR': extremetech_data,
                'Faith Technology': faith_data
            }, f, ensure_ascii=False, indent=2)
        
        # Generar y guardar datos de productos
        products_df = self.generate_products_data()
        products_df.to_csv('data/products_data.csv', index=False, encoding='utf-8')
        
        # Generar y guardar datos de ventas
        sales_df = self.generate_sales_data()
        sales_df.to_csv('data/sales_data.csv', index=False, encoding='utf-8')
        
        # Generar y guardar datos de clientes
        customers_df = self.generate_customer_data()
        customers_df.to_csv('data/customers_data.csv', index=False, encoding='utf-8')
        
        # Generar y guardar datos de mercado
        market_data = self.generate_market_data()
        with open('data/market_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(market_data, f, ensure_ascii=False, indent=2)
        
        print("Datos generados exitosamente:")
        print(f"- Productos: {len(products_df)} registros")
        print(f"- Ventas: {len(sales_df)} registros")
        print(f"- Clientes: {len(customers_df)} registros")
        print("- Perfiles de empresas y análisis de mercado")

def main():
    """
    Función principal
    """
    generator = TechDataGenerator()
    generator.save_all_data()

if __name__ == "__main__":
    main()
