"""Construye la plataforma web: python web/build.py compras_publicas.json <carpeta> [--una-pagina]

Escribe index.html y data.json. Con --una-pagina, los datos van dentro de index.html (para vistas previas)."""
import json, pathlib, sys
aqui = pathlib.Path(__file__).parent
d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); out = pathlib.Path(sys.argv[2])
faltan = [k for k in ["corte", "anual", "modalidad", "mensual", "instituciones", "riesgo", "expedientes", "calidad"] if not d.get(k)]
if faltan: sys.exit(f"Faltan secciones en la exportación: {faltan}")
criticas = [r[0] for r in d["calidad"] if r[2] == "CRITICA" and r[5] != "PASA"]
if criticas: sys.exit(f"Reglas críticas fallidas, no se publica: {criticas}")
out.mkdir(parents=True, exist_ok=True); html = (aqui / "template.html").read_text(encoding="utf-8"); datos = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
if "--una-pagina" in sys.argv: html = html.replace("let D=null/*__DATOS__*/", "let D=" + datos.replace("</", "<\\/"))
else: (out / "data.json").write_text(datos, encoding="utf-8")
if "--demo" in sys.argv:
    aviso = '<div style="background:#b3273a;color:#fff;padding:10px 20px;text-align:center;font-weight:600">VISTA PREVIA CON DATOS DE PRUEBA: las cifras y los nombres no son reales. Los datos reales llegan cuando termine la carga.</div>'
    html = html.replace("<header>", aviso + "<header>", 1)
(out / "index.html").write_text(html, encoding="utf-8"); print("index.html", f"{len(html)/1024:,.0f} KB | datos {len(datos)/1024:,.0f} KB")
