# 05 · Modelo de datos

## Capas

| Capa | Tablas | Escritura |
|---|---|---|
| Bronce | `bronze.adjudicaciones` | Agrega una carga por archivo nuevo, todo como texto |
| Plata | `silver.contratos` | Se reconstruye con la última carga |
| Oro | 6 dimensiones, 1 hecho, 5 tablas de KPI y 1 de señales | Se recalcula completa |
| Calidad | `quality.cargas`, `quality.contratos_rechazados`, `quality.resultados_dq` | Historial por ejecución |

## Modelo estrella

```mermaid
erDiagram
    dim_fecha ||--o{ fact_contratos : fecha_adjudicacion
    dim_proveedor ||--o{ fact_contratos : proveedor_key
    dim_institucion ||--o{ fact_contratos : institucion_key
    dim_modalidad ||--o{ fact_contratos : modalidad_key
    dim_objeto ||--o{ fact_contratos : objeto_key
    dim_estado ||--o{ fact_contratos : estado_key
```

**Grano de `fact_contratos`:** una fila por contrato.

| Tabla | Clave | Columnas |
|---|---|---|
| `fact_contratos` | `codigo_contrato` | proceso, fecha, 5 claves, monto, moneda, `cuenta_en_kpi`, `es_monto_extremo`, `horas_hasta_contrato` |
| `dim_fecha` | `fecha` | año, trimestre, mes, año-mes, fin de semana |
| `dim_proveedor` | `proveedor_key` | RPE, nombre (protegido en personas físicas), tipo, primera adjudicación |
| `dim_institucion` | `institucion_key` | sigla |
| `dim_modalidad` | `modalidad_key` | código, nombre, grupo, `nombre_validado` |
| `dim_objeto` | `objeto_key` | objeto |
| `dim_estado` | `estado_key` | estado, `es_vigente` |

## Decisiones

| Decisión | Motivo |
|---|---|
| Plata se reconstruye completa | Cada archivo trae toda la historia y los estados antiguos pueden cambiar; así no quedan datos viejos |
| RPE como clave del proveedor | Permite identificarlo sin usar el documento de identidad |
| Los montos extremos se marcan, no se borran | No hay prueba de que sean errores; el usuario puede ver ambos totales |
| Claves con `xxhash64` | Son estables entre ejecuciones y no necesitan una secuencia |
