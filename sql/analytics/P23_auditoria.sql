-- P23. ¿Con qué frecuencia aparece cada señal de riesgo?
-- KPI: RIE-001
SELECT anio, contratos, pct_r1, pct_r2, pct_r3, pct_r4, pct_r5, pct_r6, pct_r7, pct_r8, pct_prioridad_alta FROM gold.riesgo_anual ORDER BY anio
