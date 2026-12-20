# 06 · Calidad y validación

> **Esta página describe la validación de la primera versión, basada en el CSV.** Las 14 reglas actuales están en [`nb_06_calidad`](../src/quality/nb_06_calidad.ipynb), que además concilia la API con el CSV. Sus resultados se agregarán al terminar la primera carga.

## Reglas automáticas

Están en `nb_04_calidad` (historial del repositorio) y se guardan en `quality.resultados_dq`.

| ID | Regla | Severidad | Máximo |
|---|---|---|---|
| DQ-01 | Bronce = Plata + rechazados | Crítica | 0 |
| DQ-02 | Contratos repetidos en Plata | Crítica | 0 |
| DQ-03 | Hecho = Plata | Crítica | 0 |
| DQ-04 | Claves sin dimensión | Crítica | 0 |
| DQ-05 | Monto del hecho = `kpi_anual` | Crítica | RD$1 |
| DQ-06 | Monto por modalidad = `kpi_anual` | Crítica | RD$1 |
| DQ-07 | Datos de personas físicas en Oro | Crítica | 0 |
| DQ-08 | Fechas futuras | Crítica | 0 |
| DQ-09 | % de filas rechazadas | Aviso | 1 % |
| DQ-10 | % sin objeto especificado | Aviso | 5 % |
| DQ-11 | Montos extremos vigentes | Aviso | 0 |
| DQ-12 | Días desde la última adjudicación | Aviso | 120 |

## Resultado en Databricks (20 de diciembre de 2026)

El Job completó las cinco tareas en 2 min 56 s con las 698,307 filas.

- **Reglas críticas:** 8 de 8 pasan. Ninguna fila rechazada.
- **Avisos:** 2 de 4 pasan. Quedan abiertos DQ-11 (11 contratos vigentes de RD$10,000 millones o más por revisar) y DQ-12 (173 días desde la última adjudicación publicada).

## Cifras de control

Se calcularon con JavaScript directamente sobre el CSV, aparte del pipeline, y se comparan en `nb_06_validacion_independiente` (historial del repositorio). Coinciden **15 de 15**.

| Control | Perfilado | Databricks |
|---|---|---|
| Filas en Bronce | 698,307 | 698,307 |
| Filas rechazadas | 0 | 0 |
| Contratos en KPI | 653,295 | 653,295 |
| Monto total (miles de millones de RD$) | 1,658.2 | 1,658.19 |
| Contratos en 2025 | 87,782 | 87,782 |
| Monto en 2025 (miles de millones de RD$) | 323.7 | 323.68 |
| % top 10 en 2025 | 40.8 | 40.84 |
| % top 100 en 2025 | 63.0 | 62.99 |
| HHI en 2025 | 407 | 406.70 |
| % de diciembre en 2021 | 27.4 | 27.38 |
| Proveedores nuevos en 2025 | 2,993 | 2,993 |
| Grupos de compras repetidas | 14,931 | 14,931 |
| Contratos repetidos | 61,956 | 61,956 |
| Instituciones dependientes en 2025 | 21 | 21 |
| Excepción en 2025 (miles de millones de RD$) | 45.7 | 45.72 |

## Prueba local

`python tests/prueba_local.py` ejecuta los notebooks sin cambios en Spark y Delta, con una API simulada y unos 5,000 contratos **sintéticos**, incluidos casos con señales conocidas. Corre el pipeline dos veces para comprobar la carga incremental. Requiere `pyspark==4.0.1` y `delta-spark==4.0.0`.
