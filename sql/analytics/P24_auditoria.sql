-- P24. ¿Qué instituciones tienen mayor proporción de contratos con tres señales o más (mínimo 100 contratos, último año completo)?
-- KPI: RIE-002
WITH ref AS (SELECT max(anio) AS anio FROM gold.kpi_anual WHERE NOT es_anio_parcial)
SELECT anio, institucion, contratos, round(monto/1e6,1) AS monto_mm, prioridad_alta, pct_prioridad_alta, senales_promedio FROM gold.riesgo_institucion_anual JOIN ref USING (anio)
WHERE contratos >= 100 ORDER BY pct_prioridad_alta DESC, prioridad_alta DESC LIMIT 25
