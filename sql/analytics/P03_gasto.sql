-- P03. ¿Cuánto cuesta el contrato típico?
-- KPI: CON-004
SELECT anio, monto_mediano, round(monto/contratos,0) AS monto_promedio FROM gold.kpi_anual ORDER BY anio
