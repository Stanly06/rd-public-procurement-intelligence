-- P11. ¿Cuántos proveedores ganaron un solo contrato en toda la historia?
-- KPI: PRO-005
WITH p AS (SELECT proveedor_key, count(*) AS n FROM gold.fact_contratos WHERE cuenta_en_kpi GROUP BY proveedor_key)
SELECT count(*) AS proveedores, count_if(n=1) AS con_un_contrato, round(100*count_if(n=1)/count(*),1) AS pct FROM p
