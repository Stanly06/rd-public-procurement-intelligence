-- P18. ¿Dónde se repiten compras directas al mismo proveedor en un mes?
-- KPI: SEN-001
SELECT s.anio_mes, s.institucion, p.proveedor, s.contratos, round(s.monto,2) AS monto FROM gold.senal_compras_repetidas s
JOIN gold.dim_proveedor p USING (proveedor_key) ORDER BY s.contratos DESC, s.monto DESC LIMIT 50
