# SKILL.md - news-to-article

## Descripción
Skill para convertir noticias en artículos bilingües (español + inglés) en formato Word y enviarlos por correo. Ideal para crear materiales educativos o de aprendizaje de idiomas.

## Casos de uso
- Convertir noticias en artículos bilingües para estudiantes de idiomas.
- Automatizar la creación de materiales educativos a partir de fuentes de noticias.
- Enviar resúmenes de noticias por correo en formato editable.

## Requisitos
- **Python 3.8+**: Lenguaje principal del skill.
- **Librerías**:
  - `requests`: Para descargar el contenido de la noticia.
  - `beautifulsoup4`: Para extraer el texto de la noticia.
  - `python-docx`: Para generar el documento Word.
  - `googletrans==4.0.0-rc1`: Para traducir el contenido.
  - `smtplib`: Para enviar el correo electrónico.
- **Configuración**: Archivo `config.json` con credenciales SMTP (ej: Gmail).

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
├── SKILL.md                     # Documentación del skill
└── README.md                    # Guía de usuario
```

## Configuración
1. Crea un archivo `scripts/config.json` basado en `references/config.example.json`:
   ```json
   {
     "smtp": {
       "server": "smtp.gmail.com",
       "port": 587,
       "user": "tu_correo@gmail.com",
       "password": "tu_contraseña_o_app_password"
     },
     "sender_email": "tu_correo@gmail.com"
   }
   ```

2. Si usas Gmail, activa el acceso a "aplicaciones menos seguras" o genera una **contraseña de aplicación** (recomendado).

## Ejemplo de uso
```bash
python3 scripts/news_to_article.py "https://ejemplo.com/noticia" --output articulo.docx --email destinatario@example.com --title "Noticia de ejemplo"
```

### Argumentos
| Argumento       | Descripción                                  | Obligatorio | Valor por defecto       |
|-----------------|----------------------------------------------|-------------|-------------------------|
| `url`           | URL de la noticia                            | Sí          | -                       |
| `--output`      | Nombre del archivo Word de salida            | No          | `articulo.docx`         |
| `--email`       | Correo del destinatario                      | No          | -                       |
| `--title`       | Título del artículo                          | No          | Título de la noticia    |

## Salida
- **Documento Word**: Archivo `.docx` con el contenido bilingüe (español + inglés).
- **Correo electrónico**: Se envía el documento como adjunto si se proporciona un correo.

## Limitaciones
- La traducción automática puede no ser perfecta.
- Solo funciona con noticias en formato HTML (no PDFs o imágenes).
- Requiere conexión a internet para descargar la noticia y traducir.

## Posibles mejoras
1. Soporte para múltiples idiomas (no solo español/inglés).
2. Integración con APIs de traducción más robustas (ej: DeepL).
3. Plantillas personalizables para el documento Word.
4. Soporte para enviar correos a múltiples destinatarios.
5. Extracción de imágenes de la noticia y añadirlas al documento.