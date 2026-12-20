-- P13. ¿Qué instituciones dependen de un solo proveedor?
-- KPI: INS-002
SELECT i.anio, i.institucion, i.contratos, round(i.monto/1e6,1) AS monto_mm, i.pct_mayor_proveedor, p.proveedor
FROM gold.kpi_institucion_anual i LEFT JOIN gold.dim_proveedor p ON p.rpe = i.rpe_mayor_proveedor
WHERE i.contratos >= 30 AND i.pct_mayor_proveedor >= 50 ORDER BY i.anio DESC, i.pct_mayor_proveedor DESC
