# Prueba local: API simulada con datos sintéticos y casos conocidos; ejecuta los notebooks sin cambios en Spark + Delta
import csv, datetime as dt, io, json, time, os, pathlib, random, shutil, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession
RAIZ = pathlib.Path(__file__).resolve().parents[1]; T = pathlib.Path("/tmp/prueba_compras"); shutil.rmtree(T, ignore_errors=True); T.mkdir(); os.chdir(T)
random.seed(7); Z = lambda d: d.strftime("%Y-%m-%dT%H:%M:%S.123Z"); HOY = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
time.sleep = lambda s: None   # sin esperas entre reintentos
D = {k: [] for k in ["unidades_compra", "proveedores", "contratos", "procesos", "ofertas"]}
for u in range(1, 26): D["unidades_compra"].append(dict(codigo_unidad_compra=u, unidad_compra=f"Institución {u}", acronimo=f"INS{u}", tipo="Institución", estado="ACTIVA"))
for r in range(1, 301): D["proveedores"].append(dict(rpe=r, tipo_persona="Persona Física" if r % 10 == 0 else "Persona Jurídica", es_mipyme="Si", provincia="SANTIAGO", fecha_creacion_empresa="2015-01-01T00:00:00Z", fecha_registro_rpe="2016-01-01T00:00:00Z", campo_privado="no debe guardarse"))
MODS = {"CD": ("Compras por Debajo del Umbral", "Proceso ordinario"), "CM": ("Contratación Menor", "Proceso ordinario"), "CP": ("Comparación de Precios", "Proceso ordinario"), "LPN": ("Licitación Pública Nacional", "Proceso ordinario"), "PEEX": ("Procesos de Excepción", "Exclusividad"), "PEUR": ("Procesos de Excepción", "Urgencia")}
def agregar(i, a, u, r, m, monto, est="Cerrado", div="DOP", estimado=None, plazo=8, oferentes=3):
    cp = f"INS{u}-CCC-{m}-{a.year}-{i:05d}"; cc = f"INS{u}-{a.year}-{i:05d}"; pub = a - dt.timedelta(days=plazo + 2)
    D["procesos"].append(dict(codigo_proceso=cp, codigo_unidad_compra=u, unidad_compra=f"Institución {u}", modalidad=MODS[m][0], tipo_excepcion=MODS[m][1], titulo=random.choice(["Compra de medicamentos","Construcción de acera y contenes","Combustible para flota","Servicios de consultoría","Papelería y útiles de oficina","Adquisición varia"]), estado_proceso="ok", divisa="DOP", monto_estimado=estimado or monto, fecha_publicacion=Z(pub), fecha_fin_recepcion_ofertas=Z(pub + dt.timedelta(days=plazo)), objeto_proceso=random.choice(["Bienes", "Servicios"]), adquisicion_planeada="Si", dirigido_mipymes="No", url="u"))
    D["contratos"].append(dict(codigo_contrato=cc, codigo_proceso=cp, estado_contrato=est, fecha_adjudicacion=Z(a), divisa=div, valor_contratado=monto, descripcion="d", fecha_creacion_contrato=Z(a + dt.timedelta(minutes=3)), url_contrato="u", unidad_compra=f"Institución {u}", codigo_unidad_compra=str(u), rpe=str(r), razon_social=f'Empresa "{r}", SRL'))
    for o in range(oferentes): D["ofertas"].append(dict(id_oferta=f"O{i}-{o}", codigo_proceso=cp, rpe=str(r + o), valor_oferta=monto, estado_oferta="Cargada", estado_evaluacion="Calificada", fecha_creacion=Z(a - dt.timedelta(days=3))))
    return cc
for i in range(5000):
    agregar(i, HOY - dt.timedelta(minutes=random.randint(2000, 1500000)), random.randint(1, 25), random.randint(1, 298), random.choice(list(MODS)), round(random.lognormvariate(12, 1.5), 2), random.choice(["Activo"] * 5 + ["Cerrado"] * 6 + ["Cancelado", "Rescindido"]), random.choice(["DOP"] * 50 + ["USD"]))
# Casos con resultado conocido
A = dt.datetime(2025, 6, 10, 15); D["proveedores"].append(dict(rpe=999, tipo_persona="Persona Jurídica", fecha_creacion_empresa="2025-05-01T12:00:00Z", fecha_registro_rpe="2025-05-02T12:00:00Z"))
uno = agregar(90001, A, 3, 999, "CM", 1_850_000.0, estimado=1_000_000, plazo=0.2, oferentes=1)      # R1, R2, R3, R4, R7
limpio = agregar(90002, A, 4, 5, "CM", 900_000.0, oferentes=4)
rep = [agregar(90010 + j, A + dt.timedelta(days=j), 5, 7, "CD", 50_000.0, oferentes=0) for j in range(3)]  # R5; R1 no aplica
noche = agregar(90020, dt.datetime(2025, 7, 1, 2), 6, 8, "CM", 10_000.0)                                  # 2:00 UTC = 30 de junio en RD
D["contratos"][0]["fecha_adjudicacion"] = None; D["contratos"][1]["valor_contratado"] = "abc"
CAMPO = dict(contratos="fecha_adjudicacion", procesos="fecha_publicacion", ofertas="fecha_creacion")
def ordenar():
    for k, c in CAMPO.items(): D[k].sort(key=lambda x: x[c] or "", reverse=True)
ordenar(); CUENTA = {}
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        u = urlparse(self.path); r = u.path.split("/")[-1]; q = parse_qs(u.query); d = D[r]
        if "tablas" in u.path:
            s = io.StringIO(); w = csv.writer(s); w.writerow(["RPE", "TIPO_PERSONA", "MIPYME", "PROVINCIA", "FECHA_CREACION_EMPRESA", "FECHA_REGISTRO_RPE", "CAMPO_PRIVADO"])
            for x in d: w.writerow([x["rpe"], x["tipo_persona"], "Si", "SANTIAGO, RD", x["fecha_creacion_empresa"], x["fecha_registro_rpe"], "no\nguardar"])
            self.send_response(200); self.end_headers(); self.wfile.write(s.getvalue().encode()); return
        l, p = int(q["limit"][0]), int(q["page"][0]); CUENTA[r] = CUENTA.get(r, 0) + 1
        if r == "ofertas" and (p - 1) * l <= 1234 < p * l: self.send_response(500); self.end_headers(); return   # ficha dañada
        b = json.dumps(dict(code=200, hasError=False, payload=dict(content=d[(p - 1) * l:p * l]), page=p, limit=l, totalResults=len(d), pages=-(-len(d) // l))).encode()
        self.send_response(200); self.end_headers(); self.wfile.write(b)
srv = ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
b = (SparkSession.builder.master("local[2]").config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension").config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
   .config("spark.sql.sources.default", "delta").config("spark.sql.shuffle.partitions", "4").config("spark.ui.enabled", "false").config("spark.sql.warehouse.dir", str(T / "wh")).config("spark.driver.memory", "3g"))
spark = configure_spark_with_delta_pip(b).getOrCreate(); spark.sparkContext.setLogLevel("ERROR")
def correr(rel):
    g = {"spark": spark, "display": lambda d: d.count()}
    for c in json.loads((RAIZ / "src" / (rel + ".ipynb")).read_text())["cells"]:
        if c["cell_type"] != "code": continue
        exec("".join(c["source"]), g)
        if "parameters" in c["metadata"].get("tags", []): g.update(API=f"http://127.0.0.1:{srv.server_port}", DIR=str(T / "landing"), DIR_SPARK=str(T / "landing"), POR_PAGINA=100, DESTINO=str(T / "web"))
PASOS = ["setup/nb_00_setup", "bronze/nb_01_bronze_api", "silver/nb_02_silver_contratos", "gold/nb_03_gold_modelo", "gold/nb_04_gold_riesgo", "quality/nb_06_calidad", "exports/nb_07_exportar_web", "analytics/nb_05_preguntas_negocio"]
for n in PASOS: print("==", n); correr(n)
u = lambda s: spark.sql(s).first()[0]; f = lambda c: spark.sql(f"select * from gold.riesgo_contrato where codigo_contrato='{c}'").first()
x = f(uno); assert (x.r1, x.r2, x.r3, x.r4, x.r7) == (1, 1, 1, 1, 1) and x.prioridad == "Alta", x
x = f(limpio); assert (x.r1, x.r3, x.r4, x.r7) == (0, 0, 0, 0), x
assert all(f(c).r5 == 1 and f(c).r1 is None for c in rep)
assert str(u(f"select fecha_adjudicacion from silver.contratos where codigo_contrato='{noche}'")) == "2025-06-30"
assert u("select count(*) from quality.contratos_rechazados") == 2
assert "campo_privado" not in spark.table("bronze.api_proveedores").columns and u("select count(*) from gold.dim_proveedor where proveedor like 'Empresa%' and rpe % 10 = 0") == 0
# Segunda vuelta: incremental, con un contrato nuevo y otro que cambió de estado
antes, paginas = u("select count(*) from bronze.api_contratos"), CUENTA["contratos"]
D["contratos"][5]["estado_contrato"] = "Cancelado"; cambiado = D["contratos"][5]["codigo_contrato"]; agregar(95000, HOY - dt.timedelta(hours=1), 1, 1, "CM", 5000.0); ordenar()
for n in PASOS[:-1]: correr(n)
assert u("select count(*) from bronze.api_contratos") == antes + 1 and u(f"select estado from silver.contratos where codigo_contrato='{cambiado}'") == "Cancelado"
assert CUENTA["contratos"] - paginas < paginas, "la segunda carga no fue incremental"
for q in sorted((RAIZ / "sql/analytics").glob("*.sql")): print(q.name, spark.sql(q.read_text()).count(), "filas")
assert u("select count(*) from bronze.api_ofertas") >= len(D["ofertas"]) - 1, "se perdió más de la ficha dañada"
e = json.loads((T / "web/compras_publicas.json").read_text()); assert all(e[k] for k in ["anual", "modalidad", "instituciones", "riesgo", "expedientes", "calidad"]) and "Empresa" not in json.dumps(e)
print("TODO OK")
