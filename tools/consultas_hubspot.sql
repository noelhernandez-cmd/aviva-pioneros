-- ============================================================================
-- CONSULTAS DE HUBSPOT · Tablero de Pioneros (Walmart, Sam's y SBA)
-- Se ejecutan con la herramienta query_crm_data (SQL de HubSpot) del conector.
-- Cambia {{INICIO}}, {{FIN}} y el número del LIMIT en cada corrida:
--   una consulta idéntica devuelve el resultado en caché.
-- ============================================================================
-- Regla de kioscos (filtro común, 47 kioscos). Las 8 etiquetas "BA" no traen "SBA":
--   (kiosco LIKE '%SBA%' OR kiosco LIKE '%WM%' OR kiosco LIKE '%SAM%'
--    OR kiosco = '#0023 - CHA BA' OR kiosco = '#0274 - TUX BA' OR kiosco = '#0275 TUL - BA'
--    OR kiosco = '#0276 IXM - BA' OR kiosco = '#0277 HUA BA' OR kiosco = '#0278 TLX BA'
--    OR kiosco = '#0279 RIB - BA' OR kiosco = '#0414 - ATL BA')
-- Pipeline de solicitudes: 890269050.  Sin renovaciones: camino_de_renovacion IS NULL.
-- Etapas de venta (crédito desembolsado): Desembolso 1341580187 + Pagado 1341580189.

-- 1) VENTAS Y CRÉDITOS POR DÍA (todo el mes; comparar contra el tablero y corregir solo días que cambien)
SELECT DATE_TRUNC(closedate, 'DAY'), COUNT(*), SUM(amount_in_home_currency)
FROM DEAL
WHERE closedate >= '{{INICIO_MES}}' AND closedate <= '{{FIN}}'
  AND camino_de_renovacion IS NULL
  AND (dealstage = '1341580187' OR dealstage = '1341580189')
  AND (kiosco LIKE '%SBA%' OR kiosco LIKE '%WM%' OR kiosco LIKE '%SAM%' OR kiosco = '#0023 - CHA BA' OR kiosco = '#0274 - TUX BA' OR kiosco = '#0275 TUL - BA' OR kiosco = '#0276 IXM - BA' OR kiosco = '#0277 HUA BA' OR kiosco = '#0278 TLX BA' OR kiosco = '#0279 RIB - BA' OR kiosco = '#0414 - ATL BA')
GROUP BY DATE_TRUNC(closedate, 'DAY') LIMIT 101;

-- 2) VENTAS Y CRÉDITOS POR KIOSCO PARA LOS DÍAS NUEVOS
SELECT kiosco, DATE_TRUNC(closedate, 'DAY'), COUNT(*), SUM(amount_in_home_currency)
FROM DEAL
WHERE closedate >= '{{DIA_NUEVO}}' AND closedate <= '{{DIA_SIGUIENTE}}'
  AND camino_de_renovacion IS NULL
  AND (dealstage = '1341580187' OR dealstage = '1341580189')
  AND (<<regla de kioscos>>)
GROUP BY kiosco, DATE_TRUNC(closedate, 'DAY') LIMIT 102;
-- OJO: el rango trae también filas del último día anterior (cierres de la noche, por UTC). Usar solo las del día nuevo.

-- 3) SOLICITUDES POR DÍA (totales, para detectar cambios en días anteriores)
SELECT DATE_TRUNC(createdate, 'DAY'), COUNT(*)
FROM DEAL
WHERE createdate >= '{{INICIO_VENTANA}}' AND createdate <= '{{FIN}}'
  AND pipeline = '890269050' AND camino_de_renovacion IS NULL
  AND (<<regla de kioscos>>)
GROUP BY DATE_TRUNC(createdate, 'DAY') LIMIT 103;

-- 4) SOLICITUDES POR KIOSCO PARA LOS DÍAS NUEVOS
SELECT kiosco, DATE_TRUNC(createdate, 'DAY'), COUNT(*)
FROM DEAL
WHERE createdate >= '{{DIA_NUEVO}}' AND createdate <= '{{DIA_SIGUIENTE}}'
  AND pipeline = '890269050' AND camino_de_renovacion IS NULL
  AND (<<regla de kioscos>>)
GROUP BY kiosco, DATE_TRUNC(createdate, 'DAY') LIMIT 304;

-- 5) EMBUDO DEL MES: etapa por kiosco (cohorte de solicitudes creadas en el mes)
SELECT kiosco, dealstage, COUNT(*), SUM(amount_in_home_currency)
FROM DEAL
WHERE createdate >= '{{INICIO_MES}}' AND createdate <= '{{FIN_MES}}'
  AND pipeline = '890269050' AND camino_de_renovacion IS NULL
  AND (<<regla de kioscos>>)
GROUP BY kiosco, dealstage LIMIT 1005;

-- 6) EMBUDO DE LAS ÚLTIMAS 72 HORAS (misma consulta con la ventana reciente)
SELECT kiosco, dealstage, COUNT(*), SUM(amount_in_home_currency)
FROM DEAL
WHERE createdate >= '{{HACE_3_DIAS}}' AND createdate <= '{{FIN_MES}}'
  AND pipeline = '890269050' AND camino_de_renovacion IS NULL
  AND (<<regla de kioscos>>)
GROUP BY kiosco, dealstage LIMIT 606;

-- 7) CONTROL: totales por etapa del mes (deben coincidir con las sumas del archivo del embudo)
SELECT dealstage, COUNT(*), SUM(amount_in_home_currency)
FROM DEAL
WHERE createdate >= '{{INICIO_MES}}' AND createdate <= '{{FIN_MES}}'
  AND pipeline = '890269050' AND camino_de_renovacion IS NULL
  AND (<<regla de kioscos>>)
GROUP BY dealstage LIMIT 57;
