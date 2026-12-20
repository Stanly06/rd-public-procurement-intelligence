-- P02. ¿Qué instituciones contratan más en el último año completo?
-- KPI: INS-001
WITH ref AS (SELECT max(anio) AS anio FROM gold.kpi_anual WHERE NOT es_anio_parcial)
SELECT i.anio, rank() OVER (ORDER BY i.monto DESC) AS puesto, i.institucion, i.contratos, round(i.monto/1e6,1) AS monto_mm,
       round(100*i.monto/sum(i.monto) OVER (),2) AS pct_total
FROM gold.kpi_institucion_anual i JOIN ref USING (anio) ORDER BY puesto LIMIT 20
