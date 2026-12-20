# 07 · Despliegue

## Databricks (plataforma principal)

1. Crea una carpeta Git con este repositorio.
2. Ejecuta `src/setup/nb_01_desplegar_job`. Crea o actualiza el Job `rd_public_procurement_pipeline` y lo ejecuta.
3. El Job queda programado cada lunes a las 5:37 a. m. (America/Santo_Domingo). La primera ejecución lee toda la historia; las siguientes, solo los últimos 180 días.
4. Abre `src/analytics/nb_05_preguntas_negocio` para ver las respuestas.

El CSV de datos.gob.do es opcional y solo sirve para conciliar (`nb_90_csv_conciliacion`).

## Microsoft Fabric (opcional, sin ejecutar)

Requiere una capacidad de Fabric. Pega [`deploy/desplegar_en_fabric.py`](../deploy/desplegar_en_fabric.py) en un notebook vacío: crea el Lakehouse y los notebooks. Después ejecuta `nb_99_pipeline`.
