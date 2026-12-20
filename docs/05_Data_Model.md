# 05 · Modelo de datos

## Capas

| Capa | Tablas | Escritura |
|---|---|---|
| Bronce | `api_unidades_compra`, `api_proveedores`, `api_contratos`, `api_procesos`, `api_ofertas` | Completa la primera vez; después, `MERGE` de los últimos 180 días |
| Plata | `contratos`, `procesos`, `ofertas`, `proveedores` | Se reconstruye completa |
| Oro | 6 dimensiones, 1 hecho, tablas de KPI y 3 de riesgo (`riesgo_contrato`, `riesgo_anual`, `riesgo_institucion_anual`) | Se recalcula completa |
| Calidad | `cargas_api`, `contratos_rechazados`, `resultados_dq` | Historial por ejecución, salvo los rechazados, que se reemplazan |
| Exportación | `compras_publicas.json` en `gold.web_exports` | Se reemplaza en cada ejecución |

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
| `dim_institucion` | `institucion_key` | código de la unidad de compra, nombre, sigla |
| `dim_modalidad` | `modalidad_key` | código, nombre, grupo, `nombre_validado` |
| `dim_objeto` | `objeto_key` | objeto |
| `dim_estado` | `estado_key` | estado, `es_vigente` |

## Decisiones

| Decisión | Motivo |
|---|---|
| Bronce relee 180 días | Los contratos cambian de estado después de adjudicarse |
| Plata se reconstruye completa | Es rápida y evita que queden datos viejos |
| Un año cuenta como completo solo cuando termina | Evita comparar un año en curso con años cerrados |
| RPE como clave del proveedor | Permite identificarlo sin usar el documento de identidad |
| Los montos extremos se marcan, no se borran | No hay prueba de que sean errores; el usuario puede ver ambos totales |
| Claves con `xxhash64` | Son estables entre ejecuciones y no necesitan una secuencia |
