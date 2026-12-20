-- P19. ¿Qué contratos de monto extremo hay que verificar?
-- KPI: SEN-002
SELECT f.codigo_contrato, f.codigo_proceso, f.fecha_adjudicacion, e.estado, f.moneda, round(f.monto/1e6,1) AS monto_mm FROM gold.fact_contratos f
JOIN gold.dim_estado e USING (estado_key) WHERE f.es_monto_extremo ORDER BY f.monto DESC
