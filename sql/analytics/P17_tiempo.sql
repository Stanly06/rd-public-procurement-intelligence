-- P17. ¿Cuánto tarda en registrarse el contrato después de adjudicar?
-- KPI: TIE-003
SELECT year(fecha_adjudicacion) AS anio, percentile_approx(horas_hasta_contrato,0.5) AS horas_mediana, percentile_approx(horas_hasta_contrato,0.9) AS horas_p90,
       round(100*avg(CASE WHEN horas_hasta_contrato > 24 THEN 1 ELSE 0 END),1) AS pct_mas_de_un_dia FROM gold.fact_contratos GROUP BY 1 ORDER BY 1
