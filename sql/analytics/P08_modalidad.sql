-- P08. ¿Qué instituciones usan más la excepción (mínimo 30 contratos)?
-- KPI: MOD-004
WITH r AS (SELECT anio, institucion, contratos, round(monto/1e6,1) AS monto_mm, pct_excepcion,
                  row_number() OVER (PARTITION BY anio ORDER BY pct_excepcion DESC, monto DESC) AS puesto
           FROM gold.kpi_institucion_anual WHERE contratos >= 30)
SELECT * FROM r WHERE puesto <= 10 ORDER BY anio, puesto
