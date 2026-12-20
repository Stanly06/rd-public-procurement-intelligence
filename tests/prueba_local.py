# Prueba local: ejecuta los notebooks sin cambios con Spark + Delta y datos sintéticos con defectos conocidos
import csv, json, os, random, shutil, sys, pathlib, datetime as dt
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession
RAIZ = pathlib.Path(__file__).resolve().parents[1]; T = pathlib.Path("/tmp/prueba_compras"); shutil.rmtree(T, ignore_errors=True)
land = T/"landing"; land.mkdir(parents=True); os.chdir(T)
C = ["CODIGO_CONTRATO","CODIGO_PROCESO","ESTADO_CONTRATO","FECHA_ADJUDICACION","HORA_ADJUDICACION","VALOR_CONTRATADO","MONEDA","FECHA_CREACION_CONTRATO","HORA_CREACION_CONTRATO","OBJETO_CONTRATO","RPE","RAZON_SOCIAL","NUMERO_DOCUMENTO"]
random.seed(7); filas=[]; mods=["DAF-CD","UC-CD","DAF-CM","CCC-CP","CCC-LPN","CCC-PEEX","MAE-PEUR","CCC-PEPS"]
for i in range(6000):
    a=dt.datetime(2023,1,1)+dt.timedelta(minutes=random.randint(0,1800000)); c=a+dt.timedelta(hours=4,minutes=random.randint(0,50)); r=random.randint(1,300); ins=f"INST{random.randint(1,25)}"
    filas.append([f"{ins}-{a.year}-{i:05d}",f"{ins}-{random.choice(mods)}-{a.year}-{i:04d}",random.choice(["Activo"]*5+["Cerrado"]*6+["Cancelado","Rescindido"]),a.strftime("%Y-%m-%d"),a.strftime("%H:%M:%S"),round(random.lognormvariate(12,2),2),random.choice(["DOP"]*50+["USD"]),c.strftime("%Y-%m-%d"),c.strftime("%H:%M:%S"),random.choice(["Bienes","Servicios","Obras","N/A"]),r,f'Empresa "{r}", SRL',f"{r:011d}" if r%10==0 else f"{130000000+r}"])
for n,(j,val) in enumerate([(5,"abc"),(3,"")]): filas[n][j]=val      # monto y fecha inválidos
filas.append(list(filas[10]))                                        # repetido
filas[20][1]="INST1-RARO"; filas[21][5]=2e10; filas[21][6]="DOP"; filas[21][2]="Activo"
with open(land/"a.csv","w",encoding="utf-8",newline="") as f: w=csv.writer(f); w.writerow(C); w.writerows(filas)
b=(SparkSession.builder.master("local[2]").config("spark.sql.extensions","io.delta.sql.DeltaSparkSessionExtension").config("spark.sql.catalog.spark_catalog","org.apache.spark.sql.delta.catalog.DeltaCatalog")
   .config("spark.sql.sources.default","delta").config("spark.sql.shuffle.partitions","4").config("spark.ui.enabled","false").config("spark.sql.warehouse.dir",str(T/"wh")))
spark=configure_spark_with_delta_pip(b).getOrCreate(); spark.sparkContext.setLogLevel("ERROR")
def correr(rel):
    g={"spark":spark,"display":lambda d:d.show(5,False)}
    for c in json.loads((RAIZ/"src"/rel).read_text())["cells"]:
        if c["cell_type"]!="code": continue
        exec("".join(c["source"]),g)
        if "parameters" in c["metadata"].get("tags",[]): g.update(DIR_LOCAL=str(land),DIR_SPARK=str(land),DESCARGAR=False)
orden=["setup/nb_00_setup","bronze/nb_01_bronze_adjudicaciones","silver/nb_02_silver_contratos","gold/nb_03_gold_modelo","quality/nb_04_calidad","analytics/nb_05_preguntas_negocio"]
for n in orden+orden[:5]:                                            # la segunda vuelta comprueba que no duplica
    if (RAIZ/"src"/(n+".ipynb")).exists(): print("==",n); correr(n+".ipynb")
u=lambda s: spark.sql(s).first()[0]
assert u("select count(*) from bronze.adjudicaciones")==6001
assert u("select count(*) from quality.contratos_rechazados")==4, u("select count(*) from quality.contratos_rechazados")
assert u("select count(*) from silver.contratos where horas_hasta_contrato not between 0 and 1")==0
for f in sorted((RAIZ/"sql/analytics").glob("*.sql")):
    print(f.name, spark.sql(f.read_text()).count(),"filas")
print("TODO OK")
