-- P25. ¿Dónde hay más contratos de procesos con un solo oferente (mínimo 50 evaluados)?
-- KPI: RIE-003
SELECT anio, institucion, n_r1 AS contratos_evaluados, pct_r1 AS pct_un_oferente FROM gold.riesgo_institucion_anual WHERE n_r1 >= 50 ORDER BY anio DESC, pct_r1 DESC LIMIT 50
