-- P26. ¿Qué expedientes conviene revisar primero?
-- KPI: RIE-004
SELECT codigo_contrato, codigo_proceso, fecha_adjudicacion, institucion, modalidad, round(monto/1e6,2) AS monto_mm, oferentes, dias_plazo, senales, evaluadas, r1, r2, r3, r4, r5, r6, r7, r8, url_contrato
FROM gold.riesgo_contrato WHERE senales >= 3 ORDER BY senales DESC, monto DESC LIMIT 200
