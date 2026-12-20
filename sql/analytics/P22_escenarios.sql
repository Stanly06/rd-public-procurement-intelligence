-- P22. Hipótesis: ¿cambian las conclusiones si los montos extremos fueran errores?
-- KPI: ESC-003
SELECT anio, round(monto/1e6,1) AS con_extremos_mm, round(monto_sin_extremos/1e6,1) AS sin_extremos_mm, round(100*monto_extremo/monto,1) AS pct_en_extremos FROM gold.kpi_anual ORDER BY anio
