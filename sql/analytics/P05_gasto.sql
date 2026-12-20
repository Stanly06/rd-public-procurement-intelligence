-- P05. ¿Qué porcentaje de los contratos concentra el 80 % del monto?
-- KPI: CON-006
WITH c AS (SELECT monto, sum(monto) OVER (ORDER BY monto DESC, codigo_contrato) AS acumulado, sum(monto) OVER () AS total,
                  row_number() OVER (ORDER BY monto DESC, codigo_contrato) AS n, count(*) OVER () AS contratos FROM gold.fact_contratos WHERE cuenta_en_kpi)
SELECT min(n) AS contratos_para_80, max(contratos) AS contratos, round(100*min(n)/max(contratos),2) AS pct_contratos FROM c WHERE acumulado >= 0.8*total
