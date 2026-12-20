-- P15. ¿En qué meses se contrata más?
-- KPI: TIE-001
SELECT m.mes, sum(m.contratos) AS contratos, round(sum(m.monto)/1e6,1) AS monto_mm, round(100*sum(m.monto)/sum(sum(m.monto)) OVER (),1) AS pct_monto
FROM gold.kpi_mensual m JOIN gold.kpi_anual a USING (anio) WHERE NOT a.es_anio_parcial GROUP BY m.mes ORDER BY m.mes
