# news-to-article

Skill para convertir noticias en artículos bilingües (español + inglés) en formato Word y enviarlos por correo.

## Descripción
Este skill toma una URL de una noticia, extrae su contenido, lo traduce al inglés (o español, según el idioma original) y genera un documento Word con ambos idiomas. Luego, envía el documento por correo electrónico.

## Requisitos
- Python 3.8+
- Librerías: `requests`, `beautifulsoup4`, `python-docx`, `googletrans==4.0.0-rc1`, `smtplib`
- Cuenta de Gmail para enviar correos (o otro servicio SMTP).

## Instalación
1. Clona este repositorio:
   ```bash
   git clone https://github.com/Sancho1970/news-to-article.git
   cd news-to-article
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Configura las credenciales de correo en `scripts/config.json` (ver ejemplo en `references/config.example.json`).

## Uso
Ejecuta el script principal con una URL de noticia:
```bash
python3 scripts/news_to_article.py "<URL_DE_LA_NOTICIA>" --output articulo.docx --email destinatario@example.com
```

## Estructura del proyecto
```
news-to-article/
├── scripts/
│   ├── news_to_article.py       # Script principal
│   └── config.json              # Configuración de correo
├── references/
│   └── config.example.json      # Ejemplo de configuración
├── examples/
│   └── ejemplo.docx             # Ejemplo de salida
└── README.md                    # Este archivo
```