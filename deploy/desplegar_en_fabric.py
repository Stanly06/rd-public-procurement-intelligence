# Pegar en una celda de un notebook vacío de Fabric, dentro del workspace rd-compras-publicas.
# Crea el Lakehouse y los notebooks del repositorio. Si un notebook ya existe, actualiza su contenido.
import json, urllib.request

REPO = "https://raw.githubusercontent.com/Stanly06/rd-public-procurement-intelligence/main/src/"
LAKEHOUSE = "lh_compras_publicas"
NOTEBOOKS = ["setup/nb_00_setup", "bronze/nb_01_bronze_api", "silver/nb_02_silver_contratos",
             "gold/nb_03_gold_modelo", "gold/nb_04_gold_riesgo", "quality/nb_06_calidad", "analytics/nb_05_preguntas_negocio", "orchestration/nb_99_pipeline"]

if LAKEHOUSE not in [l.displayName for l in notebookutils.lakehouse.list()]:
    notebookutils.lakehouse.create(LAKEHOUSE, "Compras públicas de RD (DGCP)", {"enableSchemas": True})
lh = notebookutils.lakehouse.get(LAKEHOUSE)
existentes = [n.displayName for n in notebookutils.notebook.list()]
for ruta in NOTEBOOKS:
    nombre = ruta.split("/")[-1]
    nb = json.loads(urllib.request.urlopen(REPO + ruta + ".ipynb", timeout=60).read())
    nb["metadata"]["dependencies"] = {"lakehouse": {"default_lakehouse": lh.id, "default_lakehouse_name": LAKEHOUSE,
                                                    "default_lakehouse_workspace_id": lh.workspaceId}}
    contenido = json.dumps(nb, ensure_ascii=False)
    if nombre in existentes:
        notebookutils.notebook.updateDefinition(nombre, contenido, LAKEHOUSE)
    else:
        notebookutils.notebook.create(nombre, "", contenido, LAKEHOUSE)
    print("Listo:", nombre)
