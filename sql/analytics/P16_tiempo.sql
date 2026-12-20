-- P16. ¿Hay un pico de gasto en diciembre?
-- KPI: TIE-002
SELECT anio, pct_diciembre, round(pct_diciembre/(100.0/12),2) AS veces_lo_esperado FROM gold.kpi_anual WHERE NOT es_anio_parcial ORDER BY anio
