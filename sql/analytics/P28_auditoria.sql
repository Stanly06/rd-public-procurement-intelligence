-- P28. ¿Cuánto ganan las empresas recién creadas?
-- KPI: RIE-006
SELECT anio, count_if(r7=1) AS contratos, round(sum(CASE WHEN r7=1 THEN monto END)/1e6,1) AS monto_mm, round(100*count_if(r7=1)/nullif(count(r7),0),2) AS pct_de_evaluados FROM gold.riesgo_contrato GROUP BY anio ORDER BY anio
