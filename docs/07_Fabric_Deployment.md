# 07 · Despliegue en Microsoft Fabric

1. Crea el workspace `rd-compras-publicas` con capacidad de Fabric o de prueba.
2. Crea un notebook vacío y pega el contenido de [`deploy/desplegar_en_fabric.py`](../deploy/desplegar_en_fabric.py). Crea el Lakehouse `lh_compras_publicas` y los siete notebooks.
3. Ejecuta `nb_99_pipeline`. Corre del 00 al 04 en orden.
4. Abre `nb_05_preguntas_negocio` para ver las respuestas.

**Si la descarga falla:** baja el CSV desde [datos.gob.do](https://datos.gob.do/dataset/adjudicaciones-secp), súbelo a `Files/landing/adjudicaciones` y ejecuta de nuevo. El notebook usa el último archivo de esa carpeta.

**Programación:** la fuente cambia con poca frecuencia, así que basta con una ejecución mensual. Si el archivo no cambió, Bronce no lo carga otra vez.
