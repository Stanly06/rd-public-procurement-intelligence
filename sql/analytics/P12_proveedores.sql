-- P12. ¿Qué proveedores venden a más instituciones?
-- KPI: PRO-006
SELECT p.rpe, p.proveedor, count(DISTINCT f.institucion_key) AS instituciones, count(*) AS contratos, round(sum(f.monto)/1e6,1) AS monto_mm
FROM gold.fact_contratos f JOIN gold.dim_proveedor p USING (proveedor_key) WHERE f.cuenta_en_kpi GROUP BY ALL ORDER BY instituciones DESC, contratos DESC LIMIT 20
