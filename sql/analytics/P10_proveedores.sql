-- P10. ¿Entran proveedores nuevos?
-- KPI: PRO-004
SELECT anio, proveedores, proveedores_nuevos, round(100*proveedores_nuevos/proveedores,1) AS pct_nuevos FROM gold.kpi_anual ORDER BY anio
