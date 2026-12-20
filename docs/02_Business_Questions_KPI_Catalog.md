# 02 · Preguntas de negocio y catálogo de KPI

**Universo de los KPI de monto:** contratos en pesos, con monto positivo y no cancelados (`cuenta_en_kpi`). Las tasas de cancelación y rescisión usan todos los contratos.

## KPI

| ID | KPI | Fórmula | Tabla Oro |
|---|---|---|---|
| CON-001 | Monto contratado | Σ monto | `kpi_anual.monto` |
| CON-002 | Contratos | Conteo | `kpi_anual.contratos` |
| CON-003 | Monto sin extremos | Σ monto de contratos menores de RD$10,000 millones | `kpi_anual.monto_sin_extremos` |
| CON-004 | Contrato típico | Mediana aproximada del monto | `kpi_anual.monto_mediano` |
| CON-005 | Monto por objeto | Σ monto por bienes, obras y servicios | `fact_contratos` + `dim_objeto` |
| CON-006 | Pareto | % de contratos que suma el 80 % del monto | `fact_contratos` |
| MOD-001 | % de contratos por modalidad | Contratos de la modalidad / total del año | `kpi_modalidad_anual` |
| MOD-002 | % del monto por modalidad | Monto de la modalidad / total del año | `kpi_modalidad_anual` |
| MOD-003 | % por excepción | Monto de modalidades `PE*` / total | `kpi_modalidad_anual` |
| MOD-004 | % por excepción por institución | Igual, por institución | `kpi_institucion_anual.pct_excepcion` |
| PRO-001 | Top 10 | % del monto de los 10 mayores proveedores | `kpi_anual.pct_top10` |
| PRO-002 | Top 100 | % del monto de los 100 mayores | `kpi_anual.pct_top100` |
| PRO-003 | HHI | Σ (participación %)², de 0 a 10,000 | `kpi_anual.hhi` |
| PRO-004 | Proveedores nuevos | Proveedores cuya primera adjudicación es de ese año | `kpi_anual.proveedores_nuevos` |
| PRO-005 | Proveedores de un solo contrato | Proveedores con 1 contrato / total | `fact_contratos` |
| PRO-006 | Alcance del proveedor | Instituciones distintas a las que vende | `kpi_proveedor_anual.instituciones` |
| INS-001 | Monto por institución | Σ monto | `kpi_institucion_anual.monto` |
| INS-002 | Dependencia | % del monto del mayor proveedor | `kpi_institucion_anual.pct_mayor_proveedor` |
| INS-003 | Tasa de cancelación | Cancelados / todos | `kpi_institucion_anual.pct_cancelados` |
| INS-004 | Tasa de rescisión | Rescindidos / todos | `kpi_institucion_anual.pct_rescindidos` |
| TIE-001 | Estacionalidad | Monto por mes | `kpi_mensual` |
| TIE-002 | Peso de diciembre | Monto de diciembre / año (parejo sería 8.3 %) | `kpi_anual.pct_diciembre` |
| TIE-003 | Horas hasta el registro | Creación del contrato − adjudicación, en hora local | `fact_contratos.horas_hasta_contrato` |
| SEN-001 | Compras directas repetidas | 3 o más en un mes, misma institución y proveedor | `senal_compras_repetidas` |
| SEN-002 | Montos extremos | Contratos de RD$10,000 millones o más | `fact_contratos.es_monto_extremo` |
| ESC-001 | Ahorro simulado | Excepción × % trasladado × % de ahorro | `kpi_modalidad_anual` |
| ESC-002 | Trámites evitables | Contratos repetidos − grupos | `senal_compras_repetidas` |
| ESC-003 | Sensibilidad a extremos | Monto extremo / monto total | `kpi_anual` |

| RIE-001 | Frecuencia de cada señal | % de contratos evaluados con la señal activa | `riesgo_anual.pct_r1` … `pct_r8` |
| RIE-002 | Prioridad alta por institución | % de contratos con 3 señales o más | `riesgo_institucion_anual.pct_prioridad_alta` |
| RIE-003 | Un solo oferente por institución | % de contratos evaluados | `riesgo_institucion_anual.pct_r1` |
| RIE-004 | Expedientes por revisar | Contratos con 3 señales o más | `riesgo_contrato` |
| RIE-005 | Acumulación bajo el tope | Contratos por tramo de 5 % del tope | `riesgo_contrato` |
| RIE-006 | Empresas recién creadas | Contratos y monto con R7 activa | `riesgo_contrato` |

## Preguntas

Las 28 preguntas y sus consultas están en [`sql/analytics`](../sql/analytics/README.md): cinco de gasto, tres de modalidad, cuatro de proveedores, dos de instituciones, tres de tiempo, dos de señales, tres escenarios y seis de [auditoría](08_Risk_Signals_Methodology.md).

## Cómo leer una señal

Una dependencia alta puede tener una causa legítima, como un proveedor exclusivo o un contrato grande de varios años. Los KPI `SEN` e `INS-002` dicen **dónde mirar**, no qué ocurrió.
