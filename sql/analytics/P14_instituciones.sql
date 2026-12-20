-- P14. ¿Dónde se cancelan o rescinden más contratos?
-- KPI: INS-003, INS-004
WITH r AS (SELECT anio, institucion, contratos, pct_cancelados, pct_rescindidos,
                  row_number() OVER (PARTITION BY anio ORDER BY pct_cancelados + pct_rescindidos DESC, institucion) AS puesto
           FROM gold.kpi_institucion_anual WHERE contratos >= 100)
SELECT * FROM r WHERE puesto <= 10 ORDER BY anio, puesto
