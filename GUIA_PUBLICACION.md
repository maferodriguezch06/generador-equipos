# Guía rápida: publicar y entregar con un enlace

## Parte 1. Crear el repositorio en GitHub

1. Ingresa a GitHub e inicia sesión.
2. Pulsa el botón **New repository**.
3. Nombre recomendado: `organizador-equipos-creativos`.
4. Selecciona **Public**.
5. Pulsa **Create repository**.
6. En la página del repositorio, selecciona **Add file > Upload files**.
7. Sube:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - la carpeta `.streamlit`
8. Pulsa **Commit changes**.

No subas el Excel real de tus compañeros, porque contiene información personal.

## Parte 2. Publicar la aplicación

1. Entra a Streamlit Community Cloud.
2. Inicia sesión con la misma cuenta de GitHub.
3. Pulsa **Create app**.
4. Selecciona:
   - Repositorio: `organizador-equipos-creativos`
   - Rama: `main`
   - Archivo principal: `app.py`
5. Elige un nombre para el enlace.
6. Pulsa **Deploy**.

Después de unos minutos tendrás un enlace parecido a:

`https://organizador-equipos-creativos.streamlit.app`

## Parte 3. Entrega al profesor

Envía:

- El enlace de la aplicación.
- El enlace del repositorio de GitHub.
- Una explicación breve del algoritmo.
- Opcionalmente, este ZIP como copia de respaldo.

Mensaje sugerido:

> Profesor, comparto la aplicación para la conformación de equipos creativos.
> Puede utilizarla directamente desde el navegador cargando el archivo Excel.
> También adjunto el repositorio con el código fuente y la documentación.
