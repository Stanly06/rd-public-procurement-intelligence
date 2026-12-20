-- P07. ¿Cómo evoluciona la contratación por excepción?
-- KPI: MOD-003
WITH e AS (SELECT anio, sum(CASE WHEN grupo='Excepción' THEN monto END)/sum(monto)*100 AS pct FROM gold.kpi_modalidad_anual GROUP BY anio)
SELECT anio, round(pct,1) AS pct_excepcion, round(pct-lag(pct) OVER (ORDER BY anio),1) AS cambio_puntos FROM e ORDER BY anio
