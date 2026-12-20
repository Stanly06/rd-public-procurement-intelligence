# 06 · Calidad y validación

## Reglas automáticas

Están en [`nb_04_calidad`](../src/quality/nb_04_calidad.ipynb) y se guardan en `quality.resultados_dq`.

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

## Cifras de control

Se calcularon con JavaScript directamente sobre el CSV, aparte del pipeline. La ejecución en Databricks debe reproducirlas con el mismo archivo.

| Control | Valor esperado | Resultado en Databricks |
|---|---|---|
| Filas en Bronce | 698,307 | Pendiente |
| Contratos en el universo de KPI | 653,295 | Pendiente |
| Monto total | RD$1,658,200 millones | Pendiente |
| Contratos en 2025 | 87,782 | Pendiente |
| Top 10 en 2025 | 40.8 % | Pendiente |
| Grupos de compras repetidas | 14,931 | Pendiente |

## Prueba local

`python tests/prueba_local.py` ejecuta los notebooks sin cambios en Spark y Delta, con 6,001 filas **sintéticas** que incluyen defectos conocidos (monto inválido, fecha vacía, contrato repetido y modalidad desconocida). Corre el pipeline dos veces para comprobar que no duplica. Requiere `pyspark==4.0.1` y `delta-spark==4.0.0`.
