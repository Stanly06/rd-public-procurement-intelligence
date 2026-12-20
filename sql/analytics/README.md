# Analítica SQL

Cada archivo responde una pregunta de negocio sobre las tablas Oro. También están juntas en [`nb_05_preguntas_negocio`](../../src/analytics/nb_05_preguntas_negocio.ipynb).

| # | Pregunta | KPI | Consulta |
|---|---|---|---|
| P01 | ¿Cuánto contrata el Estado cada año y cómo cambia? | CON-001, CON-003 | [`P01_gasto.sql`](P01_gasto.sql) |
| P02 | ¿Qué instituciones contratan más en el último año completo? | INS-001 | [`P02_gasto.sql`](P02_gasto.sql) |
| P03 | ¿Cuánto cuesta el contrato típico? | CON-004 | [`P03_gasto.sql`](P03_gasto.sql) |
| P04 | ¿Qué se contrata: bienes, obras o servicios? | CON-005 | [`P04_gasto.sql`](P04_gasto.sql) |
| P05 | ¿Qué porcentaje de los contratos concentra el 80 % del monto? | CON-006 | [`P05_gasto.sql`](P05_gasto.sql) |
| P06 | ¿Qué peso tiene cada grupo de modalidad? | MOD-001, MOD-002 | [`P06_modalidad.sql`](P06_modalidad.sql) |
| P07 | ¿Cómo evoluciona la contratación por excepción? | MOD-003 | [`P07_modalidad.sql`](P07_modalidad.sql) |
| P08 | ¿Qué instituciones usan más la excepción (mínimo 30 contratos)? | MOD-004 | [`P08_modalidad.sql`](P08_modalidad.sql) |
| P09 | ¿Qué tan concentrado está el monto? | PRO-001, PRO-002, PRO-003 | [`P09_proveedores.sql`](P09_proveedores.sql) |
| P10 | ¿Entran proveedores nuevos? | PRO-004 | [`P10_proveedores.sql`](P10_proveedores.sql) |
| P11 | ¿Cuántos proveedores ganaron un solo contrato en toda la historia? | PRO-005 | [`P11_proveedores.sql`](P11_proveedores.sql) |
| P12 | ¿Qué proveedores venden a más instituciones? | PRO-006 | [`P12_proveedores.sql`](P12_proveedores.sql) |
| P13 | ¿Qué instituciones dependen de un solo proveedor? | INS-002 | [`P13_instituciones.sql`](P13_instituciones.sql) |
| P14 | ¿Dónde se cancelan o rescinden más contratos? | INS-003, INS-004 | [`P14_instituciones.sql`](P14_instituciones.sql) |
| P15 | ¿En qué meses se contrata más? | TIE-001 | [`P15_tiempo.sql`](P15_tiempo.sql) |
| P16 | ¿Hay un pico de gasto en diciembre? | TIE-002 | [`P16_tiempo.sql`](P16_tiempo.sql) |
| P17 | ¿Cuánto tarda en registrarse el contrato después de adjudicar? | TIE-003 | [`P17_tiempo.sql`](P17_tiempo.sql) |
| P18 | ¿Dónde se repiten compras directas al mismo proveedor en un mes? | SEN-001 | [`P18_senales.sql`](P18_senales.sql) |
| P19 | ¿Qué contratos de monto extremo hay que verificar? | SEN-002 | [`P19_senales.sql`](P19_senales.sql) |
| P20 | Hipótesis: ¿cuánto se ahorraría si parte de la excepción se licitara? (supuestos: 10 % trasladado, 5 % de ahorro) | ESC-001 | [`P20_escenarios.sql`](P20_escenarios.sql) |
| P21 | Hipótesis: ¿cuántos trámites se evitarían agrupando las compras directas repetidas? | ESC-002 | [`P21_escenarios.sql`](P21_escenarios.sql) |
| P22 | Hipótesis: ¿cambian las conclusiones si los montos extremos fueran errores? | ESC-003 | [`P22_escenarios.sql`](P22_escenarios.sql) |
| P23 | ¿Con qué frecuencia aparece cada señal de riesgo? | RIE-001 | [`P23_auditoria.sql`](P23_auditoria.sql) |
| P24 | ¿Qué instituciones tienen mayor proporción de contratos con tres señales o más (mínimo 100 contratos, último año completo)? | RIE-002 | [`P24_auditoria.sql`](P24_auditoria.sql) |
| P25 | ¿Dónde hay más contratos de procesos con un solo oferente (mínimo 50 evaluados)? | RIE-003 | [`P25_auditoria.sql`](P25_auditoria.sql) |
| P26 | ¿Qué expedientes conviene revisar primero? | RIE-004 | [`P26_auditoria.sql`](P26_auditoria.sql) |
| P27 | ¿Se acumulan contratos justo debajo del tope de cada modalidad en 2025? | RIE-005 | [`P27_auditoria.sql`](P27_auditoria.sql) |
| P28 | ¿Cuánto ganan las empresas recién creadas? | RIE-006 | [`P28_auditoria.sql`](P28_auditoria.sql) |
