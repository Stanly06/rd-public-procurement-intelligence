-- P20. Hipótesis: ¿cuánto se ahorraría si parte de la excepción se licitara? (supuestos: 10 % trasladado, 5 % de ahorro)
-- KPI: ESC-001
WITH supuesto AS (SELECT 0.10 AS parte_trasladada, 0.05 AS ahorro)
SELECT anio, round(sum(monto)/1e6,1) AS excepcion_mm, round(sum(monto)*max(parte_trasladada)*max(ahorro)/1e6,1) AS ahorro_simulado_mm
FROM gold.kpi_modalidad_anual CROSS JOIN supuesto WHERE grupo='Excepción' GROUP BY anio ORDER BY anio
