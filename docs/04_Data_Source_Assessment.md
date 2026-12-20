# 04 · Evaluación de la fuente

## Fuente principal: API de datos abiertos de la DGCP

| Atributo | Detalle |
|---|---|
| Servicio | [API de datos abiertos](https://datosabiertos.dgcp.gob.do/datos-abiertos/apidgcp/docs), versión 1 |
| Institución | Dirección General de Contrataciones Públicas (DGCP) |
| Acceso | Público, sin clave |
| Formato | JSON paginado, hasta 1,000 registros por página |
| Actualización | Continua. El 20 de diciembre de 2026 la API ya incluía contratos del 18 de diciembre |
| Frecuencia del proyecto | Semanal, lunes a las 5:37 a. m. (Santo Domingo) |

| Recurso | Registros informados por la API (20 dic. 2026) | Carga | Campos que se guardan |
|---|---:|---|---|
| `unidades_compra` | 774 | Completa | Código, nombre, sigla, tipo, estado |
| `proveedores` | 139,589 | Completa | RPE, tipo de persona, MIPYME, provincia, fechas de creación y registro |
| `contratos` | 756,308 | Incremental | Código, proceso, estado, fechas, divisa, monto, descripción, unidad de compra, RPE, razón social, enlace |
| `procesos` | unos 656,000 | Incremental | Código, modalidad, tipo de excepción, título, monto estimado, fechas, objeto, enlace |
| `ofertas` | unos 1,539,000 | Incremental | Proceso, RPE, valor, estado y evaluación |

La carga incremental vuelve a leer los últimos 180 días, porque los estados cambian después de la adjudicación.

### Comportamientos que el pipeline tiene en cuenta

1. **Páginas dañadas.** `/proveedores` responde 500 en algunas páginas. El catálogo se toma del archivo `/tablas/proveedores`; en los demás recursos, la página se divide hasta aislar la ficha que falla.
2. **Páginas lentas.** Las más profundas tardan hasta unos 14 segundos. Se usan solo 4 descargas en paralelo para no cargar el servicio.
3. **Fechas en UTC.** Se convierten a hora dominicana en Plata.
4. **Datos de contacto.** El catálogo de proveedores trae contactos y documentos. Se descartan antes de escribir.
5. **Cargas incompletas.** Si una carga completa trae menos del 98 % de lo que informa la API, el proceso se detiene.

## Fuente de contraste: CSV de datos.gob.do

| Atributo | Detalle |
|---|---|
| Conjunto | [Estadísticas de adjudicaciones transadas por el SECP](https://datos.gob.do/dataset/adjudicaciones-secp) |
| Licencia | Open Database License (ODbL) |
| Filas | 698,307, del 31 de marzo de 2015 al 30 de junio de 2026 |
| Uso | Opcional, solo para conciliar con la API (`nb_90_csv_conciliacion`) |

El portal responde 403 a las descargas automáticas de este archivo, así que se sube a mano. Su perfilado dejó tres hallazgos que siguen vigentes:

1. **Montos extremos.** Hay 18 contratos de RD$10,000 millones o más; 11 no están cancelados. Uno cancelado registra RD$103,700 millones.
2. **Diferencia horaria.** En el 91 % de las filas, la creación va entre 3.9 y 5 horas por delante de la adjudicación. Coincide con una fecha en UTC y otra en hora local.
3. **Modalidad.** El patrón del código de proceso reconoce el 100 % de las filas.
