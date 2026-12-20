-- P21. Hipótesis: ¿cuántos trámites se evitarían agrupando las compras directas repetidas?
-- KPI: ESC-002
SELECT substr(anio_mes,1,4) AS anio, sum(contratos) AS contratos, count(*) AS contratos_si_se_agrupan, sum(contratos)-count(*) AS tramites_evitados
FROM gold.senal_compras_repetidas GROUP BY 1 ORDER BY 1
