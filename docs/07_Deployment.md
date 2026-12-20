# 07 · Despliegue

## Databricks (plataforma principal)

1. Crea una carpeta Git con este repositorio.
2. Ejecuta `src/setup/nb_01_desplegar_job`. Crea o actualiza el Job `rd_public_procurement_pipeline` y lo ejecuta.
3. Baja el CSV desde [datos.gob.do](https://datos.gob.do/dataset/adjudicaciones-secp) y súbelo a `/Volumes/rd_public_procurement/bronze/landing/adjudicaciones`. Es necesario porque la DGCP responde 403 a las descargas automáticas.
4. Vuelve a ejecutar el Job. El notebook usa el último archivo de esa carpeta y omite los ya cargados.
5. Abre `src/analytics/nb_05_preguntas_negocio` para ver las respuestas.

## Microsoft Fabric (opcional, sin ejecutar)

Requiere una capacidad de Fabric. Pega [`deploy/desplegar_en_fabric.py`](../deploy/desplegar_en_fabric.py) en un notebook vacío: crea el Lakehouse y los notebooks. Sube el CSV a `Files/landing/adjudicaciones` y ejecuta `nb_99_pipeline`.
