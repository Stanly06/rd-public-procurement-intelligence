-- P06. ¿Qué peso tiene cada grupo de modalidad?
-- KPI: MOD-001, MOD-002
SELECT anio, grupo, sum(contratos) AS contratos, round(sum(monto)/1e6,1) AS monto_mm, round(sum(pct_contratos),1) AS pct_contratos, round(sum(pct_monto),1) AS pct_monto
FROM gold.kpi_modalidad_anual GROUP BY anio, grupo ORDER BY anio, monto_mm DESC
