# 08 · Auditoría con datos: señales de riesgo

## Qué puede y qué no puede decir este análisis

**Puede** mostrar patrones poco comunes en los contratos publicados y ordenar qué expedientes conviene leer primero.

**No puede** probar corrupción, fraude ni una falta. Para eso hacen falta los expedientes, los pagos, las relaciones entre personas y una investigación de la autoridad competente. Una señal suele tener una explicación legítima.

## Señales

Se calculan por contrato vigente en pesos, en [`nb_04_gold_riesgo`](../src/gold/nb_04_gold_riesgo.ipynb). Se inspiran en la guía [*Red flags in public procurement*](https://www.open-contracting.org/es/resources/red-flags-in-public-procurement-a-guide-to-using-data-to-detect-and-mitigate-risks/) (Open Contracting Partnership, 2024).

| ID | Señal | Se activa si | Explicación legítima frecuente |
|---|---|---|---|
| R1 | Un solo oferente | Un único proveedor presentó oferta en una modalidad con competencia | Mercado pequeño o bien muy especializado |
| R2 | Plazo atípicamente corto | El plazo está por debajo del percentil 5 de su modalidad y año | Urgencia justificada o fechas corregidas en el sistema |
| R3 | Por encima de lo estimado | Lo contratado supera en más de 10 % el monto estimado del proceso | Estimación desactualizada o ampliación aprobada |
| R4 | Justo bajo el umbral | El monto está entre 95 % y 100 % del tope de su modalidad (solo 2025) | Coincidencia o presupuesto ajustado al tope |
| R5 | Compras directas repetidas | 3 o más en un mes, misma institución y proveedor | Suministros recurrentes |
| R6 | Excepción sin competencia | Urgencia, emergencia, proveedor único o exclusividad | Desastres, repuestos o licencias de un fabricante |
| R7 | Empresa muy nueva | Se creó menos de 180 días antes de la adjudicación | Consorcio creado para el proyecto |
| R8 | Dependencia de un proveedor | Concentra 50 % o más del monto anual de la institución | Un contrato grande de varios años |

**Prioridad de revisión:** Alta con 3 señales o más, Media con 2, Baja con 1.

## Reglas de lectura

1. Una señal que no se puede evaluar queda **vacía**, no en cero. Por eso se publica también cuántas se evaluaron.
2. Las ocho señales pesan igual. Es una regla sencilla para ordenar, no una probabilidad de corrupción.
3. R4 solo cubre 2025, con los topes de la Resolución PNP-01-2025. Faltan los demás años.
4. R6 y R8 se solapan con decisiones legales válidas, así que no conviene leerlas solas.
5. Comparar instituciones exige cuidado: un hospital y un ministerio compran cosas distintas.

## Privacidad y publicación

- De los proveedores solo se guardan seis campos. Los documentos y datos de contacto se descartan antes de escribir.
- El nombre se muestra únicamente si consta que es una persona jurídica.
- La plataforma pública debe mostrar resultados por institución y enlazar al expediente oficial. **No debe publicar listas de proveedores "sospechosos".**

## Qué hacer con un hallazgo

1. Abrir el expediente oficial (`url_contrato`) y buscar la explicación.
2. Pedir lo que falte por la Ley 200-04 de Libre Acceso a la Información Pública.
3. Si la duda sigue, llevarla a la DGCP, la Contraloría, la Cámara de Cuentas o el Ministerio Público.
