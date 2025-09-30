"""
Web Scraper para análisis competitivo de empresas tecnológicas
ExtremeTechCR vs Faith Technology

Este script intenta extraer información de los sitios web de ambas empresas.
Nota: Algunos sitios pueden tener protecciones anti-scraping, por lo que
también se incluye un generador de datos sintéticos como respaldo.

Autor: Jefferson Jimenez
Fecha: 2024
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import json
from urllib.parse import urljoin, urlparse
import re
from fake_useragent import UserAgent
import logging

# Configuración de logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TechCompanyScraper:
    """
    Clase para realizar web scraping de empresas tecnológicas
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.ua = UserAgent()
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'es-ES,es;q=0.8,en-US;q=0.5,en;q=0.3',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
    def get_page_content(self, url, max_retries=3):
        """
        Obtiene el contenido de una página web con reintentos
        """
        for attempt in range(max_retries):
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                logger.warning(f"Intento {attempt + 1} fallido para {url}: {e}")
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)  # Backoff exponencial
                else:
                    logger.error(f"No se pudo acceder a {url} después de {max_retries} intentos")
                    return None
    
    def scrape_extremetech(self):
        """
        Extrae información de ExtremeTechCR
        """
        logger.info("Iniciando scraping de ExtremeTechCR...")
        
        base_url = "https://extremetechcr.com"
        data = {
            'company': 'ExtremeTechCR',
            'products': [],
            'services': [],
            'contact_info': {},
            'about': '',
            'categories': []
        }
        
        try:
            # Página principal
            response = self.get_page_content(base_url)
            if not response:
                return data
                
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extraer información de la empresa
            about_section = soup.find('div', class_='about') or soup.find('section', class_='about')
            if about_section:
                data['about'] = about_section.get_text(strip=True)
            
            # Buscar productos/servicios
            product_links = soup.find_all('a', href=re.compile(r'(product|service|item)', re.I))
            for link in product_links:
                product_url = urljoin(base_url, link.get('href'))
                product_data = self.scrape_product_page(product_url)
                if product_data:
                    data['products'].append(product_data)
            
            # Información de contacto
            contact_info = self.extract_contact_info(soup)
            data['contact_info'] = contact_info
            
            # Categorías
            categories = self.extract_categories(soup)
            data['categories'] = categories
            
        except Exception as e:
            logger.error(f"Error al hacer scraping de ExtremeTechCR: {e}")
        
        return data
    
    def scrape_faith_technology(self):
        """
        Extrae información de Faith Technology
        """
        logger.info("Iniciando scraping de Faith Technology...")
        
        base_url = "https://faithtechnologycr.com"
        data = {
            'company': 'Faith Technology',
            'products': [],
            'services': [],
            'contact_info': {},
            'about': '',
            'categories': []
        }
        
        try:
            # Página principal
            response = self.get_page_content(base_url)
            if not response:
                return data
                
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extraer información de la empresa
            about_section = soup.find('div', class_='about') or soup.find('section', class_='about')
            if about_section:
                data['about'] = about_section.get_text(strip=True)
            
            # Buscar productos/servicios
            product_links = soup.find_all('a', href=re.compile(r'(product|service|item)', re.I))
            for link in product_links:
                product_url = urljoin(base_url, link.get('href'))
                product_data = self.scrape_product_page(product_url)
                if product_data:
                    data['products'].append(product_data)
            
            # Información de contacto
            contact_info = self.extract_contact_info(soup)
            data['contact_info'] = contact_info
            
            # Categorías
            categories = self.extract_categories(soup)
            data['categories'] = categories
            
        except Exception as e:
            logger.error(f"Error al hacer scraping de Faith Technology: {e}")
        
        return data
    
    def scrape_product_page(self, url):
        """
        Extrae información de una página de producto específica
        """
        try:
            response = self.get_page_content(url)
            if not response:
                return None
                
            soup = BeautifulSoup(response.content, 'html.parser')
            
            product_data = {
                'url': url,
                'name': '',
                'price': '',
                'description': '',
                'category': '',
                'availability': ''
            }
            
            # Nombre del producto
            name_elem = soup.find('h1') or soup.find('h2') or soup.find('title')
            if name_elem:
                product_data['name'] = name_elem.get_text(strip=True)
            
            # Precio
            price_elem = soup.find(text=re.compile(r'\$|₡|precio', re.I))
            if price_elem:
                product_data['price'] = price_elem.strip()
            
            # Descripción
            desc_elem = soup.find('div', class_='description') or soup.find('p')
            if desc_elem:
                product_data['description'] = desc_elem.get_text(strip=True)
            
            return product_data
            
        except Exception as e:
            logger.error(f"Error al extraer producto de {url}: {e}")
            return None
    
    def extract_contact_info(self, soup):
        """
        Extrae información de contacto de la página
        """
        contact_info = {}
        
        # Teléfono
        phone_pattern = re.compile(r'(\+?506\s?)?\d{4}[\s-]?\d{4}')
        phone_match = soup.find(text=phone_pattern)
        if phone_match:
            contact_info['phone'] = phone_match.strip()
        
        # Email
        email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        email_match = soup.find(text=email_pattern)
        if email_match:
            contact_info['email'] = email_match.strip()
        
        # Dirección
        address_keywords = ['dirección', 'address', 'ubicación', 'location']
        for keyword in address_keywords:
            address_elem = soup.find(text=re.compile(keyword, re.I))
            if address_elem:
                contact_info['address'] = address_elem.strip()
                break
        
        return contact_info
    
    def extract_categories(self, soup):
        """
        Extrae categorías de productos/servicios
        """
        categories = []
        
        # Buscar en menús de navegación
        nav_links = soup.find_all('a', href=re.compile(r'(categoria|category|producto|service)', re.I))
        for link in nav_links:
            category_text = link.get_text(strip=True)
            if category_text and len(category_text) > 2:
                categories.append(category_text)
        
        return list(set(categories))  # Eliminar duplicados
    
    def save_data(self, data, filename):
        """
        Guarda los datos extraídos en formato JSON
        """
        try:
            with open(f'data/{filename}', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"Datos guardados en data/{filename}")
        except Exception as e:
            logger.error(f"Error al guardar datos: {e}")
    
    def run_scraping(self):
        """
        Ejecuta el scraping completo de ambas empresas
        """
        logger.info("Iniciando proceso de web scraping...")
        
        # Scraping de ExtremeTechCR
        extremetech_data = self.scrape_extremetech()
        self.save_data(extremetech_data, 'extremetech_data.json')
        
        # Pausa entre requests
        time.sleep(2)
        
        # Scraping de Faith Technology
        faith_data = self.scrape_faith_technology()
        self.save_data(faith_data, 'faith_technology_data.json')
        
        logger.info("Proceso de web scraping completado")
        
        return extremetech_data, faith_data

def main():
    """
    Función principal para ejecutar el scraping
    """
    scraper = TechCompanyScraper()
    extremetech_data, faith_data = scraper.run_scraping()
    
    # Crear DataFrame combinado para análisis
    all_data = []
    
    # Procesar datos de ExtremeTechCR
    for product in extremetech_data['products']:
        all_data.append({
            'company': 'ExtremeTechCR',
            'product_name': product.get('name', ''),
            'price': product.get('price', ''),
            'description': product.get('description', ''),
            'category': product.get('category', ''),
            'url': product.get('url', '')
        })
    
    # Procesar datos de Faith Technology
    for product in faith_data['products']:
        all_data.append({
            'company': 'Faith Technology',
            'product_name': product.get('name', ''),
            'price': product.get('price', ''),
            'description': product.get('description', ''),
            'category': product.get('category', ''),
            'url': product.get('url', '')
        })
    
    # Crear DataFrame y guardar
    df = pd.DataFrame(all_data)
    df.to_csv('data/combined_products_data.csv', index=False, encoding='utf-8')
    
    print("Web scraping completado exitosamente")
    print(f"Total de productos extraídos: {len(df)}")
    print(f"ExtremeTechCR: {len(extremetech_data['products'])} productos")
    print(f"Faith Technology: {len(faith_data['products'])} productos")

if __name__ == "__main__":
    main()
