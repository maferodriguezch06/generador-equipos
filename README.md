# Organizador de equipos creativos

Aplicación web desarrollada con Python y Streamlit para formar grupos diversos a
partir de un cuestionario de tipos creativos.

## Funcionalidades

- Lee archivos Excel `.xlsx` y `.xls`.
- Detecta las preguntas y su clasificación en las columnas AN y AO.
- Calcula los perfiles A, B, C y D de cada participante.
- Forma grupos minimizando la repetición de tipos creativos.
- Muestra indicadores de calidad y tiempo de ejecución.
- Exporta los resultados en Excel y CSV.

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

En Windows también se pueden usar `INSTALAR.bat` y `EJECUTAR.bat`.

## Publicar en Streamlit Community Cloud

1. Crear un repositorio nuevo en GitHub.
2. Subir `app.py`, `requirements.txt`, `.streamlit/config.toml` y este README.
3. Entrar a Streamlit Community Cloud con GitHub.
4. Seleccionar el repositorio.
5. Indicar `app.py` como archivo principal.
6. Pulsar **Deploy**.
7. Compartir el enlace terminado en `.streamlit.app`.

## Privacidad

No se incluye el archivo real del cuestionario porque puede contener nombres y
correos. Cada usuario carga su archivo directamente desde la aplicación.
