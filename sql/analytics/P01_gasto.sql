-- P01. ¿Cuánto contrata el Estado cada año y cómo cambia?
-- KPI: CON-001, CON-003
SELECT anio, contratos, round(monto/1e6,1) AS monto_mm, round(monto_sin_extremos/1e6,1) AS monto_sin_extremos_mm,
       round(100*(monto_sin_extremos/lag(monto_sin_extremos) OVER (ORDER BY anio)-1),1) AS variacion_pct, es_anio_parcial
FROM gold.kpi_anual ORDER BY anio
