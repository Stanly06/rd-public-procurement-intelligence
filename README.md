# RD Public Procurement Intelligence Platform

**Plataforma de inteligencia de compras públicas de la República Dominicana**

Proyecto de ingeniería de datos e inteligencia de negocios que convierte los datos abiertos de la Dirección General de Contrataciones Públicas (DGCP) en un modelo confiable, con arquitectura Medallion en **Databricks**. Los notebooks también están preparados para Microsoft Fabric, aunque ahí no se han ejecutado.

**Tecnologías:** Databricks (Free Edition) · Unity Catalog · Delta Lake · PySpark · SQL · Power BI

[Documentación](docs/README.md) · [Requerimientos](docs/01_Business_Requirements_Document.md) · [KPI](docs/02_Business_Questions_KPI_Catalog.md) · [Hipótesis](docs/03_Hypotheses.md) · [Preguntas en SQL](sql/analytics/README.md)

> **Estado: en actualización.** La primera versión procesó el CSV oficial (698,307 contratos) y coincidió en 15 de 15 [controles independientes](docs/06_Data_Quality.md). La segunda usa la API oficial, se ejecuta cada lunes y agrega señales de riesgo; su primera carga completa está pendiente de validar. Las cifras de esta página son de la primera versión.

## El problema

El Estado dominicano publica sus contratos, pero el archivo no trae columna de institución ni de modalidad, mezcla monedas y contratos cancelados, y contiene montos que hay que verificar. Así es difícil responder preguntas básicas: quién contrata, a quién, cómo y cuándo.

## Los datos en cifras

| | |
|---|---|
| **698,307** contratos | Marzo de 2015 a junio de 2026 |
| **31,812** proveedores | Identificados por su RPE |
| **673** prefijos de institución | Extraídos del código de proceso |
| **28** preguntas de negocio | 19 sobre hechos, 3 escenarios y 6 de [auditoría](docs/08_Risk_Signals_Methodology.md) |
| **14** reglas de calidad | 9 críticas, que detienen el pipeline |
| **8** señales de riesgo | Por contrato; indican qué revisar, no prueban irregularidades |

## Primeros hallazgos del perfilado

- El **1.7 %** de los contratos suma el **80 %** del monto.
- En 2025, las modalidades competitivas sumaron el **79 %** del monto con el **7 %** de los contratos.
- Diciembre es el mes de mayor monto en 2017–2025: **14.4 %**, frente al 8.3 % de un reparto parejo.
- En 2025, los contratos de RD$10,000 millones o más pesan el **32 %** del monto, así que cada total se muestra con y sin ellos.

Son montos contratados y nominales, no pagos. Una señal indica dónde revisar, **no prueba una irregularidad**. El detalle está en [hipótesis y escenarios](docs/03_Hypotheses.md).

## Arquitectura

```mermaid
flowchart LR
    A[API oficial<br/>DGCP] -->|cada lunes,<br/>incremental| B[(Bronce<br/>texto original)]
    B -->|tipos, zona horaria,<br/>modalidad, privacidad| C[(Plata<br/>contratos)]
    B -.->|motivo| R[(Rechazados)]
    C --> D[(Oro<br/>modelo estrella, KPI<br/>y señales de riesgo)]
    D --> Q{{14 reglas<br/>de calidad}}
    Q --> S[28 preguntas SQL]
    Q --> P[Power BI]
```

## Repositorio

| Carpeta | Contenido |
|---|---|
| [`docs/`](docs/README.md) | BRD, KPI, hipótesis, fuente, modelo, calidad y despliegue |
| [`src/`](src) | Notebooks de preparación, Bronce, Plata, Oro, calidad y preguntas |
| [`resources/jobs/`](resources/jobs/rd_public_procurement_pipeline.job.json) | Definición del Job de Databricks |
| [`sql/analytics/`](sql/analytics/README.md) | Una consulta por pregunta de negocio |
| [`deploy/`](deploy/desplegar_en_fabric.py) | Opcional: despliegue en Fabric (sin ejecutar) |
| [`tests/`](tests/prueba_local.py) | Prueba completa con datos sintéticos |
| [`powerbi/`](powerbi/README.md) | Medidas DAX y diseño del informe |

## Hoja de ruta

| Fase | Estado |
|---|---|
| Negocio, KPI e hipótesis | Completa |
| Perfilado de la fuente | Completa |
| Notebooks Bronce, Plata, Oro y calidad | Completos |
| Ejecución en Databricks y validación | Completa |
| Preguntas en SQL | 22 respondidas con datos reales; 6 de auditoría por ejecutar |
| Ingesta automática por API y señales de riesgo | Primera carga por validar |
| Nombres de instituciones y modalidades | Incluidos en la ingesta por API |
| Informe de Power BI y plataforma web | Pendiente |

**Fuente:** [DGCP, datos.gob.do](https://datos.gob.do/dataset/adjudicaciones-secp), licencia ODbL. Proyecto independiente, sin relación con la DGCP.

**Stanly Fernández** · [LinkedIn](https://www.linkedin.com/in/stanly-fernandez-data/) · [Portafolio](https://stanly06.github.io/) · [GitHub](https://github.com/Stanly06)
