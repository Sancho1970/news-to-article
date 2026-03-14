#!/usr/bin/env python3
"""
news_to_article.py - Skill para convertir noticias en artículos bilingües (español + inglés) en formato Word y enviarlos por correo.
"""

import argparse
import json
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
import requests
from bs4 import BeautifulSoup
from googletrans import Translator
from docx import Document


def extraer_texto_noticia(url):
    """Extrae el texto principal de una noticia desde una URL."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Eliminar elementos no deseados (scripts, estilos, etc.)
        for element in soup(['script', 'style', 'nav', 'footer', 'iframe', 'img']):
            element.decompose()
        
        # Extraer el texto principal (esto puede variar según la página)
        articulo = soup.find('article')
        if articulo:
            texto = articulo.get_text(separator='\n', strip=True)
        else:
            # Si no hay <article>, tomar el cuerpo completo y limpiar
            texto = soup.get_text(separator='\n', strip=True)
            # Eliminar líneas vacías o muy cortas
            texto = '\n'.join([linea for linea in texto.split('\n') if len(linea) > 20])
        
        return texto
    except Exception as e:
        print(f"Error al extraer la noticia: {e}")
        return None


def traducir_texto(texto, idioma_origen="auto", idioma_destino="en"):
    """Traduce el texto usando googletrans."""
    try:
        translator = Translator()
        traduccion = translator.translate(texto, src=idioma_origen, dest=idioma_destino)
        return traduccion.text
    except Exception as e:
        print(f"Error al traducir: {e}")
        return None


def crear_documento_word(texto_original, texto_traducido, titulo, output_path):
    """Crea un documento Word con el texto original y traducido."""
    try:
        doc = Document()
        doc.add_heading(titulo, level=1)
        
        # Añadir texto original
        doc.add_heading("Texto original:", level=2)
        doc.add_paragraph(texto_original)
        
        # Añadir texto traducido
        doc.add_heading("Traducción:", level=2)
        doc.add_paragraph(texto_traducido)
        
        doc.save(output_path)
        print(f"Documento guardado en: {output_path}")
        return True
    except Exception as e:
        print(f"Error al crear el documento Word: {e}")
        return False


def enviar_correo(destinatario, asunto, cuerpo, adjunto_path, config):
    """Envía un correo con el documento adjunto."""
    try:
        msg = MIMEMultipart()
        msg['From'] = config['sender_email']
        msg['To'] = destinatario
        msg['Subject'] = asunto
        
        msg.attach(MIMEText(cuerpo, 'plain'))
        
        # Adjuntar archivo
        with open(adjunto_path, "rb") as adjunto:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(adjunto.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename="{os.path.basename(adjunto_path)}"')
        msg.attach(part)
        
        # Conectar al servidor SMTP
        with smtplib.SMTP(config['smtp']['server'], config['smtp']['port']) as server:
            server.starttls()
            server.login(config['smtp']['user'], config['smtp']['password'])
            server.send_message(msg)
        
        print(f"Correo enviado a: {destinatario}")
        return True
    except Exception as e:
        print(f"Error al enviar el correo: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Convertir una noticia en un artículo bilingüe y enviarlo por correo.')
    parser.add_argument('url', help='URL de la noticia')
    parser.add_argument('--output', default='articulo.docx', help='Nombre del archivo Word de salida')
    parser.add_argument('--email', help='Correo del destinatario')
    parser.add_argument('--title', help='Título del artículo (opcional)')
    args = parser.parse_args()
    
    # Cargar configuración de correo
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    if not os.path.exists(config_path):
        print(f"Error: Archivo de configuración no encontrado en {config_path}")
        print("Crea un archivo 'config.json' basado en 'references/config.example.json'")
        return
    
    with open(config_path, 'r') as f:
        config = json.load(f)
    
    # Extraer texto de la noticia
    print(f"Extrayendo texto de: {args.url}")
    texto_original = extraer_texto_noticia(args.url)
    if not texto_original:
        print("No se pudo extraer el texto de la noticia.")
        return
    
    # Traducir texto
    print("Traduciendo texto...")
    texto_traducido = traducir_texto(texto_original, idioma_destino="en" if texto_original else None)
    if not texto_traducido:
        print("No se pudo traducir el texto.")
        return
    
    # Crear documento Word
    titulo = args.title if args.title else "Artículo bilingüe"
    if not crear_documento_word(texto_original, texto_traducido, titulo, args.output):
        return
    
    # Enviar correo si se proporcionó un email
    if args.email:
        asunto = f"Artículo bilingüe: {titulo}"
        cuerpo = f"Adjunto encontrarás el artículo bilingüe generado a partir de la noticia: {args.url}"
        if not enviar_correo(args.email, asunto, cuerpo, args.output, config):
            print("El documento Word se creó, pero no se pudo enviar el correo.")
    else:
        print("Documento Word creado. No se envió correo (no se proporcionó destinatario).")


if __name__ == "__main__":
    main()