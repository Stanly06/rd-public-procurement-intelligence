-- P27. ¿Se acumulan contratos justo debajo del tope de cada modalidad en 2025?
-- KPI: RIE-005
WITH u AS (SELECT * FROM VALUES ('CD',248085.66D),('CM',1860642.55D),('CP',5644812.73D) AS t(modalidad,tope)),
     b AS (SELECT r.modalidad, floor(20*monto/tope)*5 AS pct_del_tope FROM gold.riesgo_contrato r JOIN u ON r.modalidad = u.modalidad WHERE anio = 2025 AND objeto IN ('Bienes','Servicios') AND monto <= 1.2*tope)
SELECT modalidad, pct_del_tope, count(*) AS contratos FROM b GROUP BY modalidad, pct_del_tope ORDER BY modalidad, pct_del_tope
