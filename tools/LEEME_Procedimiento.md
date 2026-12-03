# Cómo jalamos los datos de HubSpot al tablero de Pioneros

**Qué es:** el tablero no se conecta solo a HubSpot. Cada actualización ("actualiza nuestro sitio web") hace tres cosas:
1. Corre **consultas SQL** en HubSpot (ver `consultas_hubspot.sql`).
2. Arma un **parche JSON** con los días nuevos (ver `ejemplo_parche.json`).
3. Lo carga al `index.html` con **dos scripts de Python**: `hub_apply.py` (ventas, créditos, solicitudes, horas y cortes acumulados) y `merge_funnel.py` (embudo de aprobados).

## 1. Reglas de negocio (no cambiarlas sin avisar)
| Concepto | Regla |
|---|---|
| **Solicitud** | Deal del pipeline **890269050**, por `createdate`, sin renovaciones (`camino_de_renovacion` vacío). Incluye clientes que regresan a pedir un crédito nuevo en el kiosco. |
| **Venta / sueño** | Deal en etapa **Desembolso (1341580187)** o **Pagado (1341580189)**, por `closedate`, sin renovaciones. |
| **Excluidos** | Cancelado, Precancelación en la venta y todo lo que tenga `camino_de_renovacion`. El equipo de renovaciones (Navani Fuentes, Daniela Martinez, María Renée León) no cuenta como Pioneros. |
| **Día** | Hora de **México (UTC−6, sin horario de verano)**. Para agrupar por día usar siempre `DATE_TRUNC(…,'DAY')`. |
| **Kioscos** | 47: etiquetas con `SBA`, `WM` o `SAM`, más 8 etiquetas "BA": `#0023 - CHA BA`, `#0274 - TUX BA`, `#0275 TUL - BA`, `#0276 IXM - BA`, `#0277 HUA BA`, `#0278 TLX BA`, `#0279 RIB - BA`, `#0414 - ATL BA`. Teziutlán (`#1143`) se agrega cuando abra. |
| **Corte oficial** | Último día hábil **completo**. Los descansos (26/nov) y el día en curso no son corte. |

**Etapas del pipeline:** Rechazado 1341410959 · Aprobado 1341410960 · Carga de documentos 1341410963 · Documentos verificados 1341580180 · Preparando desembolso 1341580186 · Desembolso 1341580187 · Error en desembolso 1341580188 · Pagado 1341580189 · Precancelación 1341580191 · Renovación enviada 1341410957.

## 2. Pasos de cada actualización
1. **Ventas del mes completo** (consulta 1). Comparar contra el tablero: solo se corrigen los días que difieran (cancelaciones o créditos nuevos).
2. **Solicitudes** (consulta 3) para detectar cambios y **consulta 4** para los días nuevos por kiosco.
3. **Ventas por kiosco de los días nuevos** (consulta 2).
4. **Horas** de los créditos nuevos: `consulta_horas_search.json` (herramienta de búsqueda por registros, no SQL).
5. **Control:** el total por kiosco debe cuadrar con el total del día (ventas, créditos, solicitudes y horas).
6. Armar el parche y aplicarlo: `python3 hub_apply.py parche.json index.html`. El script **recalcula todos los cortes acumulados del mes** y avisa si alguno cambió.
7. **Embudo:** consultas 5 y 6, guardar cada resultado como líneas `kiosco|etapa|conteo|monto` (código de 4 dígitos y etapa abreviada: A, CD, DV, PD, ER, P, D, PC, RE, R) y correr `python3 merge_funnel.py mes.txt reciente.txt <corte> <desde> index.html`. Validar con la consulta 7: las sumas por etapa deben ser iguales.
8. Probar el tablero (todas las pestañas sin errores), subir a GitHub y publicar.

## 3. Cálculo del embudo (`merge_funnel.py`)
Fila por kiosco = `[tasa de aprobación, aprobados, desembolsados, venta, recientes sin desembolsar, monto reciente, pendientes del mes, monto pendiente]`.
- **Aprobados** = todas las etapas menos Rechazado y Renovación enviada. **Tasa** = aprobados ÷ (aprobados + rechazados).
- **Desembolsados y venta** = Desembolso + Pagado.
- **Pendientes** = Aprobado + Carga de documentos + Documentos verificados + Preparando desembolso + Error en desembolso.
- **Recientes** = pendientes de la ventana de 72 horas (misma lógica, desde la fecha de inicio indicada).

## 4. Trampas conocidas
1. Una consulta SQL **idéntica** devuelve el resultado en caché: cambia el número del `LIMIT`.
2. `closedate = 'AAAA-MM-DD'` agrupa con otra frontera de día que `DATE_TRUNC`: usar siempre `DATE_TRUNC`.
3. Máximo **50 grupos de filtro**: no combinar varios OR de etapas con los de kiosco.
4. La consulta SQL por registros devuelve filas incompletas: para horas y detalle usar la búsqueda de registros.
5. Los rangos `>= … <=` del SQL traen también el cierre nocturno del día anterior (por UTC): usar solo las filas del día nuevo.
6. Datos de pago y FPD **no** viven en HubSpot: la calidad viene del archivo de riesgos que carga el equipo.

## 5. Para el cambio al CRM Aviva
Hay que conseguir, en la nueva fuente, el equivalente de: **kiosco** (con su código de 4 dígitos), **fecha de creación** de la solicitud, **fecha y hora de desembolso**, **monto**, **etapa** (las 10 de arriba), **marca de renovación** y **pipeline**. Con eso solo cambian las consultas; el resto del proceso se queda igual.

## Nota de diciembre
- Teziutlán es el kiosco `#0486 - TEZ SBA` (ya entra en el filtro porque trae `SBA`): son 48 kioscos desde diciembre.
- `hub_apply.py` también lee `STORE_MASTER_EXTRA` para saber el formato de tiendas nuevas.
- Si el mes no existe en `MONTH_CUTS`, agregar `'AAAA-MM':[]` antes de correr `hub_apply.py`.
