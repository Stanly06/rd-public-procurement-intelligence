# 04 · Evaluación de la fuente

| Atributo | Detalle |
|---|---|
| Conjunto | [Estadísticas de adjudicaciones transadas por el SECP, 2015–2026](https://datos.gob.do/dataset/adjudicaciones-secp) |
| Institución | Dirección General de Contrataciones Públicas (DGCP) |
| Licencia | Open Database License (ODbL) |
| Formato | CSV, UTF-8, separado por comas, 13 columnas, unos 105 MB |
| Filas | 698,307 |
| Cobertura | 31 de marzo de 2015 a 30 de junio de 2026 |
| Actualización | El portal registra un cambio el 21 de julio de 2026; la frecuencia no está confirmada |

## Columnas

| Columna | Uso | Observación |
|---|---|---|
| `CODIGO_CONTRATO` | Clave | Sin repetidos |
| `CODIGO_PROCESO` | Origen de institución y modalidad | `INSTITUCIÓN-ÁREA-MODALIDAD-AÑO-NÚMERO` |
| `ESTADO_CONTRATO` | Vigencia | 10 estados; 44,738 cancelados |
| `FECHA_` / `HORA_ADJUDICACION` | Tiempo | Hora local |
| `VALOR_CONTRATADO` | Monto | 199 filas en cero |
| `MONEDA` | Filtro | DOP salvo 260 contratos (USD, EUR, GBP) |
| `FECHA_` / `HORA_CREACION_CONTRATO` | Tiempo | Todo indica que está en UTC |
| `OBJETO_CONTRATO` | Dimensión | `N/A` en 31,386 filas |
| `RPE` | Clave del proveedor | Registro de Proveedores del Estado |
| `RAZON_SOCIAL`, `NUMERO_DOCUMENTO` | Proveedor | 60,620 filas con documento de 11 dígitos (personas físicas) |

## Hallazgos del perfilado

1. **Diferencia horaria.** En el 91 % de las filas, la creación va entre 3.9 y 5 horas por delante de la adjudicación. Es lo esperable si una está en UTC y la otra en hora dominicana (UTC−4). Corregida, la mediana baja a unos 2 minutos. Es una inferencia: la DGCP no lo documenta.
2. **Montos extremos.** Hay 18 contratos de RD$10,000 millones o más; 11 no están cancelados. Uno cancelado registra RD$103,700 millones.
3. **Modalidad.** El patrón del código reconoce el 100 % de las filas. Nueve siglas tienen el nombre confirmado y el resto figura como `nombre_validado = no`.
4. **Institución.** Se obtienen 673 prefijos distintos. Algunos pueden ser la misma institución con otra sigla; falta la tabla de equivalencias.
