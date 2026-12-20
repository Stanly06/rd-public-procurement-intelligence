-- P04. ¿Qué se contrata: bienes, obras o servicios?
-- KPI: CON-005
SELECT year(f.fecha_adjudicacion) AS anio, o.objeto, count(*) AS contratos, round(sum(f.monto)/1e6,1) AS monto_mm
FROM gold.fact_contratos f JOIN gold.dim_objeto o USING (objeto_key) WHERE f.cuenta_en_kpi GROUP BY ALL ORDER BY anio, monto_mm DESC
