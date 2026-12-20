# 01 · Documento de requerimientos de negocio (BRD)

**Plataforma de Inteligencia de Compras Públicas de la República Dominicana**

| Atributo | Detalle |
|---|---|
| Versión | 1.0 |
| Inicio | Diciembre de 2026 |
| Responsable | Stanly Fernández |
| Plataforma | Databricks (Unity Catalog, PySpark, SQL) y Power BI |
| Fuente | Dirección General de Contrataciones Públicas (DGCP), datos abiertos |
| Tipo | Proyecto de portafolio; no es un producto de la DGCP |

## 1. Resumen ejecutivo

La DGCP publica un archivo con los contratos adjudicados por el Estado dominicano desde 2015: 698,307 contratos al 30 de junio de 2026. El archivo es público, pero difícil de usar. No trae columna de institución ni de modalidad, mezcla monedas, incluye contratos cancelados y contiene montos que hay que verificar.

Esta plataforma lo convierte en un modelo confiable que responde cuánto se contrata, quién contrata, a quién, con qué modalidad y cuándo.

## 2. Problemas de negocio

| ID | Problema | A quién afecta | Cómo se mide |
|---|---|---|---|
| PN-1 | No se puede ver el gasto por institución ni modalidad, porque el archivo no trae esas columnas | Analistas, periodistas, ciudadanía | CON, INS, MOD |
| PN-2 | Se desconoce cuánto dependen las instituciones de pocos proveedores | Gerentes de compras, auditores | PRO, INS-002 |
| PN-3 | El peso de la contratación por excepción no se sigue en el tiempo | Órgano rector, control interno | MOD-003, MOD-004 |
| PN-4 | Las compras directas repetidas quedan ocultas entre cientos de miles de filas | Auditores | SEN-001 |
| PN-5 | El gasto se concentra al final del año y complica la planificación | Planificación y finanzas | TIE-001, TIE-002 |
| PN-6 | Unos pocos montos muy altos cambian los totales y pueden ser errores de digitación | Todos los usuarios | SEN-002, ESC-003 |
| PN-7 | Las mipymes no saben qué instituciones compran ni con qué modalidad | Proveedores | INS-001, PRO-004 |

## 3. Objetivos

1. Cargar el 100 % de las filas publicadas y explicar cada fila rechazada.
2. Publicar un modelo estrella con una sola definición por KPI.
3. Responder 28 preguntas de negocio con SQL reproducible.
4. Separar siempre hechos, señales e hipótesis.
5. Señalar qué contratos conviene auditar primero, sin acusar a nadie.
6. Alimentar un informe de Power BI desde la capa Oro.

## 4. Usuarios

Los usuarios son potenciales, porque es un caso de portafolio.

| Usuario | Decisión que apoya |
|---|---|
| Auditor o control interno | Qué contratos e instituciones revisar primero |
| Gerente de compras | Dónde consolidar compras y reducir la dependencia |
| Proveedor o mipyme | A qué instituciones ofrecer y con qué modalidad |
| Periodista o investigador | Qué tendencias merecen una investigación |
| Analista de datos | Un conjunto limpio y documentado |

## 5. Requerimientos funcionales

| ID | Requerimiento | Dónde se cumple |
|---|---|---|
| RF-01 | Descargar los datos de la API oficial cada semana | `nb_01_bronze_api` |
| RF-02 | Leer solo lo reciente y actualizar lo que cambió, sin duplicar | `nb_01_bronze_api` |
| RF-03 | Guardar los datos originales sin cambios | `bronze.api_*` |
| RF-04 | Extraer institución y modalidad del código de proceso | `nb_02_silver_contratos` |
| RF-05 | Guardar las filas rechazadas con su motivo | `quality.contratos_rechazados` |
| RF-06 | Modelo estrella y tablas de KPI | `nb_03_gold_modelo` |
| RF-07 | Detener el pipeline si falla una regla crítica | `nb_06_calidad` |
| RF-08 | Responder las preguntas de negocio en SQL | `nb_05_preguntas_negocio`, `sql/analytics/` |
| RF-10 | Calcular señales de riesgo explicables por contrato e institución | `nb_04_gold_riesgo` |
| RF-09 | Informe interactivo | `powerbi/` (planificado) |

## 6. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-01 | **Privacidad:** los documentos de identidad no salen de Bronce y los nombres de personas físicas no llegan a Plata ni a Oro |
| RNF-02 | **Idempotencia:** ejecutar el pipeline dos veces da el mismo resultado |
| RNF-03 | **Trazabilidad:** cada fila de Bronce conserva archivo, huella y fecha de carga |
| RNF-04 | **Portabilidad:** PySpark y Delta estándar, para poder llevar el proyecto a Microsoft Fabric |
| RNF-05 | **Lenguaje responsable:** una señal nunca se presenta como prueba de irregularidad |

## 7. Alcance

**Incluido:** contratos publicados por la DGCP desde 2015, en las cinco áreas de KPI y los escenarios hipotéticos.

**Fuera de alcance:** pagos realizados, precios unitarios, beneficiarios finales y conclusiones legales. El archivo no trae esos datos.

## 8. Supuestos y restricciones

- El monto es el **valor contratado**, no lo pagado. Un contrato puede cubrir varios años.
- Los montos son nominales: no están ajustados por inflación.
- 2015 y 2026 son años parciales y no se comparan con años completos.
- La Ley 47-25 rige las compras públicas desde enero de 2026, así que las modalidades pueden cambiar desde esa fecha.
- El CSV responde 403 a las descargas automáticas. Por eso la ingesta usa la API oficial de datos abiertos, que es pública y no pide clave.

## 9. Criterios de éxito

| Criterio | Meta |
|---|---|
| Bronce = Plata + rechazados | Diferencia 0 |
| Filas rechazadas | ≤ 1 % |
| Reglas críticas de calidad | Todas pasan |
| Preguntas respondidas | 28 de 28 |
| Totales del pipeline contra el perfilado independiente | Iguales (ver [documento 06](06_Data_Quality.md)) |
