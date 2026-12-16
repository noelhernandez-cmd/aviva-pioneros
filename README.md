# Dashboard Pioneros AVIVA · Insumos y gestión comercial

Dashboard interno para seguimiento comercial y operativo de los Pioneros de **Walmart, Sam's Club y Super Bodega Aurrera (SBA)**. Integra metas, ventas, productividad, cobertura de tiendas, Mesa de Riesgos, reconocimientos y análisis ejecutivo.

**Sitio:** https://noelhernandez-cmd.github.io/aviva-pioneros/  
**Repositorio:** https://github.com/noelhernandez-cmd/aviva-pioneros  
**Última actualización de documentación:** 19 de octubre de 2026.

> Herramienta interna de seguimiento. Las proyecciones son estimaciones basadas en los cortes disponibles y no equivalen a ventas de cierre definitivas.

## Módulos actuales

- **Resumen operativo e insumos:** panorama general de tiendas, inventario, cobertura y pendientes.
- **Métricas comerciales:** venta acumulada, objetivos, ritmo, proyección, avance y desglose por vertical/tienda.
- **Seguimiento de productividad:** solicitudes, aprobaciones, desembolsos y objetivos operativos.
- **Mesa de Riesgos:** detección de promotores con proyección inferior al 80%, seguimiento y recuperación.
- **Resultados de recuperación:** comparativos entre proyección inicial y posterior, filtros por semana y fecha de corte, variación en puntos porcentuales y seguimiento por colaborador.
- **Reconocimientos:** mensajes personalizados que se pueden copiar y pegar en Slack.
- **Reporte ejecutivo mensual:** comparativo de casos inicialmente en riesgo frente a su resultado real al cierre, por formato.
- **AVIVA BRAIN / historial:** vistas de seguimiento incluidas en la interfaz.

## Metas: dos conceptos distintos

1. **Meta formal o global asignada:** objetivo oficial fijo. Para octubre de 2026 es **MX$ 4,690,000**. No se modifica automáticamente por vacantes, bajas ni redistribuciones.
2. **Meta general ajustada:** suma de objetivos operativos de tiendas; sí cambia cuando se agregan, retiran o modifican metas por cobertura. Después de retirar Jiutepec, la referencia operativa de octubre es **MX$ 5,460,000**.

Nunca sustituir la meta formal por la ajustada ni mezclar sus porcentajes de avance.

### Corte comercial validado

Al **11 de octubre de 2026, cierre del día**, el desglose validado de **39 tiendas con venta** suma **MX$ 2,349,100**:

| Vertical | Venta acumulada |
| --- | ---: |
| Walmart | MX$ 816,000 |
| Sam's | MX$ 330,100 |
| SBA | MX$ 1,203,000 |
| **Total** | **MX$ 2,349,100** |

El cálculo debe incluir todas las tiendas del desglose, incluida **0412 Periférico Mérida (MX$ 12,000)**. San Martín Texmelucan WM (0365) registra **MX$ 91,600** en este corte.

### Cobertura y vacantes

- **Jiutepec (0407):** Oscar Luna, baja el 12/10/2026; nunca inició operaciones en tienda. Se retira su meta operativa de **MX$ 102,000** de octubre, sin afectar la meta formal asignada. Mantener la tienda como vacante, sin venta ni solicitudes atribuidas.
- **Santín (0443):** Emmanuel, baja el 09/10/2026; seguimiento como vacante.
- Conservar los movimientos e historial comercial previos sin atribuir ventas futuras a personas que ya no están activas.

## Mesa de Riesgos: reglas de negocio

**Umbral:** una proyección de cierre **inferior al 80%** identifica un caso activo en riesgo. Alcanzar **80% o más** implica salir del listado de pendientes; alcanzar **100% o más** merece reconocimiento especial.

### Continuidad semanal

- Al iniciar una semana nueva, arrastrar únicamente a los promotores que **seguían por debajo del 80% al último corte de la semana anterior**.
- Si aún no existe un corte nuevo, mostrar explícitamente que se usa el **último corte disponible**; no presentar esos datos como ventas del nuevo día.
- Los recuperados de la semana anterior permanecen en su historial y reconocimientos, pero no en la lista de pendientes de la semana actual.
- **N.º de caídas:** episodios separados de entrada/reingreso a riesgo, después de haber salido. Permanecer en riesgo dos semanas seguidas **no** significa dos caídas.
- **Semanas consecutivas en riesgo:** número de semanas seguidas por debajo del 80%. Se reinicia tras recuperarse. Es una columna distinta de N.º de caídas.
- Registrar fechas de ingreso, mensaje y salida cuando estén disponibles. Preservar el historial de reincidencias.

**Nota técnica:** el conteo de semanas consecutivas depende de los cortes históricos registrados; se debe validar con semanas futuras y evitar deducir eventos que no existan en los datos.

### Resultados de recuperación

Se muestra la evolución por colaborador, kiosco y formato: proyección inicial, proyección actual, diferencia en **puntos porcentuales (pp)**, N.º de caída, semanas consecutivas y resultado.

El desglose semanal por **Walmart / Sam's / SBA** permite revisar comparados, mejoraron, recuperados del 80 al 99.9%, quienes proyectan 100% o más y quienes retrocedieron.

Distinguir siempre:
- **Mejoró, pero sigue debajo del 80%:** avance positivo; requiere acompañamiento, sin marcarlo como recuperado.
- **Recuperado entre 80% y 99.9%:** salió de riesgo; mensaje de impulso para sostener el ritmo y llegar al 100%.
- **Proyecta 100% o más:** felicitación especial por la recuperación y proyección de cumplimiento o superación.

Los botones **Copiar mensaje** preparan texto personalizado para Slack. **No envían mensajes automáticamente** ni confirman su entrega.

### Cierre mensual e historias de recuperación

Al finalizar el mes, comparar la **primera proyección en riesgo** con el **resultado real de cierre** y presentar por formato:
- Total de personas inicialmente en riesgo, sin duplicar reincidencias.
- Superaron el 100%, mejoraron, quedaron sin cambio o retrocedieron.
- Historias destacadas de quienes comenzaron proyectando un cierre bajo y terminaron cumpliendo o superando la meta.

Antes del último día del mes, el informe definitivo permanece **pendiente de cierre**. Las recuperaciones semanales y proyecciones no deben presentarse como resultados reales finales.

## Datos y persistencia

La aplicación se sirve desde GitHub Pages y contiene lógica del dashboard en `index.html`. Parte del estado de métricas, seguimientos y eventos de riesgo se conserva en **localStorage del navegador**, separado por mes. Esto implica que:

- Los datos guardados localmente pueden variar entre navegadores, equipos o perfiles.
- Publicar cambios en GitHub **no sincroniza automáticamente** esos registros locales.
- Los cortes incorporados directamente en el código y los registros guardados en el navegador deben distinguirse claramente.
- Para un historial auditable compartido, queda pendiente una fuente de datos centralizada y persistente.

## Estado y próximos controles de calidad

- [x] Metas formal y ajustada diferenciadas.
- [x] Corte comercial del 11/oct incorporado y total corregido.
- [x] Jiutepec excluido de la meta operativa.
- [x] Seguimiento de Mesa de Riesgos y filtros semanales.
- [x] Tabla de resultados por formato y mensajes de reconocimiento por nivel.
- [x] Columna de semanas consecutivas separada de caídas.
- [x] Estructura del reporte ejecutivo de cierre mensual.
- [ ] Validar con cortes futuros el arrastre semanal, reincidencias y semanas consecutivas.
- [ ] Verificar consistencia de datos entre dispositivos y considerar persistencia centralizada.
- [ ] Confirmar al cierre del mes los resultados reales e historias de éxito.
- [ ] Validar la visualización pública tras cada despliegue.

## Regla de actualización de cortes · checklist obligatoria

**Cada vez que llegue información nueva (ventas, solicitudes o tasas), se actualizan TODOS los campos vinculados en el mismo cambio.** Ningún corte se considera cargado hasta completar esta lista.

### Corte de ventas (`METRIC_MONTH_SALES_AAAAMMDD`)
1. Crear el objeto del corte con la venta acumulada por kiosco (`Formato|Kiosco`).
2. Sumarlo al acumulado del mes que alimenta `disbActual` (`METRIC_MONTH_SALES_20261016_ALL`); el corte anterior conserva su propio acumulado.
3. Agregarlo a `METRIC_DAILY_CUTS_AAAAMM` (comparativo diario de los mensajes de Mesa de Riesgos).
4. Agregarlo a `riskSalesRegistry()` (rachas, historial semanal y Reconocimientos).
5. Agregarlo al borrador de AVIVA BRAIN y actualizar sus etiquetas de “avance al DD/MM”.
6. Mover la fecha de corte por defecto en `calcProjectionDefault()`; el tablero siempre abre en el corte más reciente.
7. Revisar movimientos internos con atribución por persona (p. ej. Texmelucan → Tulancingo).

### Corte de solicitudes (`METRIC_MONTH_REQUESTS_AAAAMMDD`)
1. Crear el objeto con las solicitudes acumuladas por kiosco.
2. Ponerlo primero en la cadena de prioridad de `reqActual` y en la lista de llaves del mes.
3. Agregarlo a los cortes diarios (`reqSrc` y acumulado de solicitudes del día).

### Embudo por tienda (`STORE_FUNNEL_AAAAMM`)
**Cadencia:** el embudo solo se integra en momentos clave: dos empujes a mitad de mes (Noel lo comparte un jueves por la noche para los mensajes del viernes; p. ej. en noviembre los jueves 12 y 19/20) y el cierre del último día del mes. La tarjeta y el mensaje muestran el embudo **solo cuando su `cut` coincide con la fecha de corte de ventas vigente**; con el siguiente corte diario desaparece solo. El snapshot del último día del mes se guarda en `brainFunnelByMonth()` como cierre del mes para AVIVA BRAIN.
Con cada archivo de kioscos (aprobación, aprobados, créditos, venta por tienda): actualizar `rows` y `cut`. El % de desembolso se calcula como créditos ÷ aprobados y el monto promedio como venta ÷ créditos; validar contra el corte de ventas del mismo día.

### Tasas reales por formato (`FORMAT_REAL_RATES_AAAAMM`)
Actualizar solicitudes, aprobación, desembolso, ticket y fecha de corte cuando llegue un nuevo reporte global.

### Verificación antes de publicar
- Totales por formato contra la captura recibida.
- Días hábiles transcurridos y restantes (se trabaja de lunes a domingo, excepto jueves).
- Una tarjeta de Mesa de Riesgos de muestra, Desempeño, Reconocimientos y Power Up HoS con la fecha nueva.
- Publicar en GitHub Pages y confirmar que el build corresponde al último commit.

## Desarrollo y publicación

La rama `main` alimenta el sitio de GitHub Pages. Los cambios pueden tardar unos minutos en publicarse. Para revisar una actualización, abrir el sitio y, si es necesario, forzar recarga del navegador.

No incluir en el repositorio datos sensibles, credenciales o tokens de Slack.


## Actualización operativa · 19 de octubre de 2026

### Pestaña de Vacantes

El dashboard contempla una vista de vacantes priorizadas por productividad histórica promedio, para orientar cobertura y reclutamiento. **Los datos siguientes son referencias comunicadas para seguimiento; no constituyen un nuevo corte de ventas validado.**

| Tienda | Agosto | Septiembre | Octubre (referencia) | Promedio simple de los 3 meses | Seguimiento |
| --- | ---: | ---: | ---: | ---: | --- |
| Jiutepec | $126,700 | $29,500 | $0 | $52,066.67 | Ingreso a capacitación programado 20/oct |
| Hospital General | $79,800 | $10,000 | $0 | $29,933.33 | Ingreso a tienda programado 21/oct |
| Santín–Vedio | Sin dato | $8,000 | $24,000 | $16,000 (2 meses disponibles) | Vacante, pendiente de confirmar cobertura |
| La Cruz | Sin dato | Sin dato | $0 | No calculable | Vacante; último lugar de prioridad por referencia cero |

**Criterios:** calcular promedios únicamente sobre meses con dato explícito, sin confundir ausencia de dato con ventas cero; ordenar por promedio descendente y mostrar los ingresos *programados* como tales hasta confirmar su realización. La situación de cobertura puede cambiar con nuevas confirmaciones. Los datos anteriores de octubre no deben interpretarse como cierre mensual.

### Rentabilidad por vertical · diseño pendiente de datos financieros

Se propone una sección para **Walmart, Sam's Club y Super Bodega Aurrera** con comparativos de utilidad, margen, porcentaje de tiendas rentables, tiempo al punto de equilibrio, evolución mensual, impacto de vacantes y reconocimiento de mejoras.

- Distinguir **punto de equilibrio mensual** (ingresos del mes ≥ costos del mes) de **recuperación acumulada de inversión** (utilidad acumulada ≥ 0).
- Medir por separado quién llega primero a rentabilidad, quién presenta mayor margen y quién aporta más utilidad absoluta.
- Incorporar una vista ejecutiva por vertical y desglose por tienda, además de simulación con parámetros explícitos.
- **Pendiente:** recibir y validar ingresos, costos, P&L, fechas de inicio y definiciones contables. No publicar utilidades, márgenes ni tiempos como reales hasta disponer de fuentes verificadas.

### Integración con HubSpot · propuesta, no conectada al sitio

Se contempla utilizar HubSpot como fuente de datos comerciales para solicitudes, etapas, montos y fechas, sujeto a los campos y permisos disponibles. **Conectar HubSpot a ChatGPT no sincroniza automáticamente GitHub Pages.** Para actualizaciones automáticas del sitio se requiere una integración independiente y segura (backend o tarea programada), mapeo de identificadores, validación de datos y control de acceso. Nunca publicar tokens, credenciales ni datos personales sensibles en archivos públicos del repositorio.

### Calidad y despliegue

- Conservar una copia o referencia de la última versión estable antes de modificar la interfaz.
- Validar carga inicial, navegación, filtros, pestaña Vacantes y consistencia de totales después de cada despliegue.
- Diferenciar claramente cortes confirmados, datos locales del navegador, proyecciones y ejemplos.
- La actualización de este README **no modifica** el código del dashboard ni confirma que una funcionalidad nueva esté implementada.

## Asignación de metas y movimiento interno · 19 de octubre de 2026

**Metas asignadas (octubre 2026, asignadas por Noel):** 0444 Nicolás Romero Sam's MX$ 70,000 · 0446 Tulancingo Sam's MX$ 100,000 · 0391 Pachuca Sam's MX$ 60,000 · 0264 Plaza El Paseo Walmart MX$ 75,000 · 0365 San Martín Texmelucan Walmart MX$ 125,000 (antes MX$ 310,000).

- **Meta formal:** sin cambio, **MX$ 4,690,000** (Walmart 1,730,000 · SBA 2,350,000 · Sam's 610,000).
- **Meta ajustada (suma de metas por tienda):** **MX$ 5,480,000** (Walmart 2,030,000 · SBA 2,710,000 · Sam's 740,000). Santín (0443) queda sin meta por ser vacante.

**Movimiento interno:** Miguel Vaquero Llanos pasó de 0365 Texmelucan a 0446 Tulancingo Sam's el 12/10/2026. Mijael Gonzalez Espinoza ingresó a 0365 Texmelucan el 12/10/2026.

- Para **seguimiento por persona** (calculadora, Mesa de Riesgos, reconocimientos), Miguel suma los **MX$ 91,600 y 34 solicitudes** de Texmelucan al corte del 11/10, con meta de mes completo. A Mijael se le descuentan esos montos del total de Texmelucan y su meta de MX$ 125,000 corre desde su ingreso.
- Para **totales por formato y cumplimiento formal**, se conserva la venta real de cada tienda: los MX$ 91,600 siguen contando para Walmart.
- La regla está en `OCT_PERSON_ATTRIBUTION_20261019` dentro de `index.html`.

## Corte comercial · 19 de octubre de 2026 (cierre del día)

Venta acumulada por formato: **Walmart MX$ 1,493,989 · SBA MX$ 1,955,300 · Sam's MX$ 700,100 · Total MX$ 4,149,389** (43 tiendas). Se cargó en `METRIC_MONTH_SALES_20261019`; las solicitudes se mantienen al último corte disponible. La fecha de corte de la Mesa de Riesgos y de la calculadora ya no se adelanta a los datos: si hoy es posterior al último corte, se usa el último corte disponible.

**Solicitudes al 19/10 (HubSpot, deals de octubre):** 1,549 en 38 kioscos (Walmart 604 · SBA 737 · Sam's 208), cargadas en `METRIC_MONTH_REQUESTS_20261019`. Los kioscos SBA 0452, 0453, 0454, 0455 y 0456 no aparecen en el reporte de HubSpot; conservan su último dato disponible hasta confirmar su registro.

## Mensajes de Mesa de Riesgos · comparativo diario (20/10/2026)

Los botones **Copiar mensaje** del Plan de recuperación y del Plan de impulso comercial usan el **día en que se envía el mensaje** (no el día del corte) para elegir las recomendaciones, y abren con el comparativo contra el corte anterior: venta y solicitudes sumadas, y si la proyección mejoró, retrocedió o se mantuvo (en puntos porcentuales). El tono se ajusta si la persona está por encima del 100% o del 80%.

Para que el comparativo funcione con cada corte nuevo, agregarlo al final de `METRIC_DAILY_CUTS_202610`.

## Desempeño con historial e incentivos · 20/10/2026

La vista **Desempeño** permite filtrar por formato y nivel (también tocando la tarjeta del nivel) y ordenar por proyección, % real, venta o incentivo estimado. Por promotor muestra agosto y septiembre (venta, % de meta e incentivo final, de los archivos de incentivos) y octubre (venta actual, meta, % real, proyección, nivel e incentivo estimado).

- El historial está en `INCENTIVE_HISTORY_2026` y se asigna **por persona** (correo), aunque haya cambiado de kiosco. Correcciones manuales: 0411 → ana.dominguezr@, 0278 → joan.vazquez@, 0456 → amairani.guzman@. Las filas previas de 0264, 0265 (agosto), 0267, 0276 (agosto), 0365 y 0391 pertenecen a personas anteriores y no se atribuyen al pionero actual.
- El esquema está en `INCENTIVE_SCHEME_2026`. El incentivo de octubre es una **estimación**: venta proyectada × % de bono (categoría y cumplimiento) × multiplicador de la última calidad (B si no hay historial), bloqueado si las solicitudes proyectadas no alcanzan el último candado. Usa la meta asignada completa y no incluye Power Up.

## Power Up HoS · octubre 2026

Tablero dentro de **Desempeño** para el reto de activación: 10 kioscos elegibles (debajo del 80% en septiembre) definidos en `POWERUP_HOS_202610`; no participan 0391, 0264 y 0409 por bajas (los nuevos ingresos no entran). Activación = kioscos con venta ≥80% de su meta de octubre ÷ 10; piso para competir 40% (4 kioscos); premio MX$ 12,500 para un solo HoS. Muestra activados al corte, activación proyectada, lo que falta para el 80% y el ritmo diario necesario. La evaluación oficial es al cierre del mes con datos de la empresa.

## Corte comercial · 20 de octubre de 2026 (cierre del día)

Walmart MX$ 1,587,489 · SBA MX$ 2,062,487 · Sam's MX$ 765,100 · **Total MX$ 4,415,076**. Cargado en `METRIC_MONTH_SALES_20261020` y agregado a `METRIC_DAILY_CUTS_202610` y al historial de impacto semanal. Sin solicitudes nuevas en este corte (se conservan las del 19/10); los mensajes omiten la comparación de solicitudes cuando el corte no las trae.

**Solicitudes al 20/10 (HubSpot):** 1,653 en 38 kioscos (Walmart 650 · SBA 779 · Sam's 224), en `METRIC_MONTH_REQUESTS_20261020`. Los 5 kioscos SBA que no aparecen en HubSpot (0452–0456) conservan su último dato.

## Corte comercial · 21 de octubre de 2026 (cierre del día)

Walmart MX$ 1,659,489 · SBA MX$ 2,145,687 · Sam's MX$ 794,100 · **Total MX$ 4,599,276**. Cargado en `METRIC_MONTH_SALES_20261021` (historial diario e impacto semanal incluidos). Sin solicitudes nuevas en este corte; se conservan las del 20/10.

**Solicitudes al 21/10 (HubSpot):** 2,030 en 43 kioscos, en `METRIC_MONTH_REQUESTS_20261021`. Desde este corte el reporte incluye los kioscos SBA 0452–0456, que antes no venían en las capturas. El comparativo diario de solicitudes solo se muestra cuando el kiosco trae dato en ambos cortes.

## Fichas de Mesa de Riesgos · embudo de solicitudes (22/10/2026)

- Los botones (Descargar ficha PNG, Copiar mensaje, Enviado) quedan **fuera** del recuadro de la ficha, en ambas fichas: la imagen descargada termina en el mensaje de ánimo.
- Bloque nuevo en el Plan de recuperación y el Plan de impulso comercial (`riskFunnelHTML`): **alcance de solicitudes** (real y proyectado vs. la meta mínima de solicitudes de la calculadora), **alcance de venta** (real y proyectado), **venta por solicitud** contra la esperada (ticket × % aprobación × % desembolso del formato) y **solicitudes necesarias para la meta $**, (22/10: se retiran «venta por solicitud» y la lectura del embudo; la fila queda: alcance de solicitudes · alcance venta · venta para la meta $ · solicitudes para la meta).

**Tasas reales por formato (octubre, corte 21/10)** en `FORMAT_REAL_RATES_202610`: Walmart 37% aprobación · 72% desembolso · ticket MX$ 8,780; SBA 35% · 74% · MX$ 7,152; Sam's 52% · 72% · MX$ 8,726. La lectura del embudo de las fichas compara cada kiosco contra estas tasas reales; la calculadora conserva sus supuestos.

## Reconocimientos con fuerzas interiores y movimiento semanal (22/10/2026)

Cada formato representa una fuerza (Walmart · Esfuerzo, SBA · Superación, Sam's · Disciplina) con símbolo, frase y una pose de Avi. Cada tarjeta muestra el movimiento contra los viernes anteriores (🔥 semanas consecutivas en el mismo lugar, ⬆ subió, «pasó del Xº al Yº», ↩ regresa, ✨ nuevo), calculado por persona con el corte disponible de cada jueves (`recognitionHistory`). La felicitación cambia según el lugar y el movimiento, e incluye la distancia al lugar de arriba o la ventaja sobre el 2º. Para solicitudes por día no hay historial semanal.

**Rumbo al podio:** recuadro con 4º, 5º y 6º lugar por formato (`recognitionNextBox`), con la distancia al 3er lugar y un botón «Copiar impulso» con mensaje para cada uno.

## Corte comercial · 23 de octubre de 2026 (cierre del día)

- Ventas: total $4,785,626 (WM $1,749,089 · SBA $2,212,437 · Sam’s $824,100). El 22/10 fue jueves de descanso.
- Solicitudes: 2,131 (WM 721 · SBA 1,152 · Sam’s 258).
- Corrección: la fecha de corte guardada en el navegador ya no deja la Mesa de Riesgos en un corte anterior; siempre abre en el más reciente.

## 10 · Distribución (24/10/2026)

- Nueva pestaña con la clasificación territorial de los 46 kioscos (hoja de Comercial “Hoja 67”, columna *Categoria Población*).
- Gráfica circular por categoría de población, filtrable por formato; concentración y ritmo por estado; comparativo capital estatal o su zona metropolitana / conurbado de CDMX / resto; “Mismo contexto, distinto resultado”; tabla por kiosco.
- Promedio mensual = venta desde el primer mes con colocación ÷ meses activos. Ritmo maduro = promedio sin el mes de apertura, con el mes en curso proyectado. Venta por tienda, no por persona. Los kioscos vacantes no entran en promedios.
- Correcciones aplicadas en la pestaña: Tlalnepantla (0454) y Teotihuacán (0456) se asignan al Estado de México. Observaciones pendientes de validar en la hoja: Tlaxcala, Nichupte, Chimalhuacán y Forjadores.

## AVIVA BRAIN · Comportamiento por ola (24/10/2026)

- Primer bloque de la pestaña 07: una línea por ola de apertura (tiendas que abrieron el mismo mes) y eje X en meses de vida (Mes 1, Mes 2…), con filtro por formato.
- Se grafica la venta promedio por tienda de cada ola, no el total. Mes 1 = primer mes con colocación de cada tienda. El mes en curso va proyectado al cierre (línea punteada).
- Línea de referencia: meta promedio por tienda del formato en el mes vigente. Olas definidas por el mes de apertura de la hoja de Comercial (`BRAIN_WAVE_OPENING`).

## Corte comercial · 24 de octubre de 2026 (cierre del sábado)

- Ventas: total $5,055,316 (WM $1,869,679 · SBA $2,319,537 · Sam’s $866,100).
- Solicitudes: 2,237 (WM 752 · SBA 1,208 · Sam’s 277).
- Actualizados con la checklist: acumulado del mes, cortes diarios, registro de ventas, AVIVA BRAIN, olas, Distribución y fecha de corte por defecto (24/10, día hábil 20 de 26).

## Corte comercial · 25 de octubre de 2026 (cierre del domingo)

- Fuente: Excel `Ventas_y_solicitudes_octubre_2026.xlsx` (pestaña Consolidado, validada contra las pestañas por formato y la de solicitudes).
- Ventas: total $5,332,715 (WM $1,911,779 · SBA $2,485,336 · Sam’s $935,600).
- Solicitudes: 2,384 (WM 790 · SBA 1,297 · Sam’s 297).
- Día hábil 21 de 26.

## Embudo por tienda en Mesa de Riesgos y Plan de impulso (26/10/2026)

- Fuente: `Kioscos_WM_SBA_SAMS.xlsx` al 25/10 (aprobación, aprobados, créditos y venta por tienda). La columna “% desembolso” del archivo no era consistente; se calcula como créditos ÷ aprobados.
- Cada tarjeta muestra aprobación, desembolso, aprobados sin desembolsar y monto promedio contra su formato, más la principal palanca (y una segunda cuando también pesa).
- Palancas: solicitudes, aprobación, desembolso y monto; se elige la que más venta sumaría en los días hábiles restantes con la conversión real de la tienda. Solicitudes va primero si el ritmo es menor al 60% de la meta, salvo que otra palanca valga más del doble.
- El mensaje copiado incluye el embudo y la palanca de la tienda.

## AVIVA BRAIN · Resumen mensual por tienda (26/10/2026)

- Panel con filtros de mes, formato y tienda. Todas las tiendas: tabla del mes ordenable y fila de totales. Una tienda: historial mes a mes y promedio histórico (la venta promedio usa solo meses cerrados).
- Columnas: productividad (solicitudes por día hábil), % aprobación, aprobados, % desembolso (créditos ÷ aprobados), créditos, monto promedio (venta ÷ créditos) y venta por tienda.
- El embudo existe desde octubre 2026 (`STORE_FUNNEL_202610`). Al cierre de cada mes, agregar su snapshot en `brainFunnelByMonth()`; los meses anteriores muestran solo venta.

## AVIVA BRAIN · Desarrollo y crecimiento del canal (26/10/2026)

- Unifica "Comportamiento por ola" y "Tendencia de colocación" en un solo panel. La Tendencia anterior queda oculta (`#brainTrendLegacy`) sin borrar su código.
- Indicadores de colocación acumulada (total y por formato). Filtros: formato (Todos, Walmart, SBA, Sam’s), vista (por mes de vida/olas o por mes calendario), métrica en calendario (promedio por tienda, colocación total, variación mes a mes) y tienda.
- Con una tienda seleccionada: en olas, la tienda contra el promedio de su ola; en calendario, la tienda contra el promedio por tienda de su formato. El mes en curso va proyectado al cierre.

## Meta de referencia por tienda y simplificación de AVIVA BRAIN (26/10/2026)

- Meta de referencia mensual por tienda (`BRAIN_META_REF`): Walmart $125,000 · SBA $120,000 · Sam’s $100,000.
- Desglose por tienda: montos en verde Aviva; en lugar de la variación contra el mes anterior, muestra el % de cumplimiento contra la meta de referencia (azul ≥100%, naranja 80–99%, rojo <80%). El mes en curso usa la proyección al cierre; los meses previos a la apertura se muestran como “—”.
- Desarrollo y crecimiento del canal: la línea punteada es la meta de referencia; métricas en calendario: promedio por tienda, colocación total, tiendas con venta y cumplimiento vs meta. Las tablas de tienda muestran % de la meta.
- “Tiendas y productividad mensual” queda oculto (`#brainBarsLegacy`): su información está en el panel unificado.

## Mesa de Riesgos y Reconocimientos · semanas dinámicas, evolución y comunicado (26/10/2026)

- Mesa de Riesgos: selector de MES (conectado al mes general) y semanas generadas automáticamente para cada mes (lunes a domingo, recortadas al mes). La semana actual se selecciona por defecto. El corte de cada semana es el último disponible dentro de ella.
- Resultados de recuperación: “Evolución semanal por tienda” reemplaza el Impacto semanal (oculto en `#riskWeeklyExecutive`). Tienda, ingreso, proyección inicial (primer corte del mes con ≥3 días hábiles del pionero actual), proyección por semana, cambio en pp y semana clave. Filtros: formato, orden (mejora, caída, proyección) y mostrar (todas, iniciaron <80%, hoy <80%, bajaron).
- Reconocimientos · Comunicado semanal: con un formato y el criterio “Colocación” genera el Lunes de Colocación; con “Colocación promedio por día”, el Miércoles de Productividad. Podio + todas las tiendas, en colores por proyección contra su meta (verde ≥100%, naranja 80–99%, rojo <80%), vacantes al final. Descarga PNG y mensaje estandarizado para Slack (semana vs. semana anterior, podio, los que más colocaron, los que escalaron, a acelerar, sin movimiento, sin desembolsos y vacantes). Reemplaza los playbooks externos.
- Evolución semanal: “Ingresó a la Mesa” es la primera fecha en que la proyección quedó debajo del 80%; “Salió” la primera en que volvió a ≥80%; “Tardó” en días hábiles; “Ingresos” cuenta las veces que entró a la zona en el mes. Una entrada o salida se confirma solo si se sostiene dos cortes seguidos (salvo el último corte). Filtros: pasaron por la Mesa, reingresaron, siguen en la Mesa; orden por recuperación más rápida o más ingresos.

- Cierre de semana: la fecha límite y las rutas de la tarjeta usan el día real del cierre de semana (domingo, o el último día del mes si cae antes; p. ej. sábado 31 de octubre).

## Corte comercial · 26 de octubre de 2026 (cierre del lunes)

- Fuente: `Ventas_y_solicitudes_octubre_2026_con_Los_Pinos.xlsx` (una pestaña sin columna de formato; formato asignado desde el catálogo; Los Pinos 0408 venía en una fila sin número de kiosco).
- Ventas: $5,540,215 (WM $1,983,779 · SBA $2,565,836 · Sam’s $990,600). Solicitudes: 2,512 por tienda (el archivo señala 2,506 en la imagen original; se usan las cifras por tienda).
- Día hábil 22 de 26 (restan 27, 28, 30 y 31; el 29 es jueves de descanso). El embudo del 25/10 deja de mostrarse en tarjetas y mensajes.

## Coberturas (corte 26/10, actualizado 27/10/2026)

- Hospital General (0409): cubierta por Edgard Ramírez Carrillo desde el 21/10. Jiutepec (0407): cubierta desde el 26/10 (nombre del pionero pendiente). Dejan de aparecer como vacantes en Meta Global, Vacantes y el comunicado; su meta de octubre se mantiene en $0 por ingresar en la última semana del mes.
- La Cruz (0450) y Santín (0443): onboarding desde el 27/10, en tienda el domingo 01/11 con mes completo. En octubre siguen como vacantes (meta $0); desde noviembre se consideran cubiertas (`coverageOverrides` con `startDate: 2026-11-01`). Pioneros: Jiutepec (0407) Pedro Manuel Morales Flores · Santín (0443) Salvador Curiel Salero · La Cruz (0450) Marisol Ruiz Encino.

## Corte comercial · 27 de octubre de 2026 (cierre del martes)

- Fuente: `Ventas_solicitudes_octubre_2026_actualizado.xlsx`. Ventas $5,737,995 (WM $2,051,779 · SBA $2,674,616 · Sam’s $1,011,600). Solicitudes 2,589: Jorobas (0449) venía en 104, menor al corte previo (109); se mantiene 109, lo que explica la diferencia con el total reportado (2,590). Jiutepec (0407) se integra con 1 solicitud y $0.
- Día hábil 23 de 26 (restan 28, 30 y 31). Se supera el 120% de la meta formal.

## Kioscos maduros (28/10/2026)

- Todos los kioscos abrieron en 2026, salvo Chalco (0023), abierto en mayo de 2024 (`BRAIN_MATURE_STORES`). Chalco no entra al análisis por olas; en Distribución su ritmo no descuenta un mes de apertura.
- Río Blanco (0279) y Plaza Romos (0441) se consideran de abril de 2026 porque ya colocaban desde ese mes (la hoja de Comercial indica julio y agosto; pendiente de corregir allá).

## Comunicados: Miércoles de Productividad por solicitudes (28/10/2026)

- “Productividad promedio por día” (solicitudes por día hábil) genera el Miércoles de Productividad; colores por solicitudes al día en los tres formatos: verde más de 3, naranja de 2.1 a 3, rojo 2 o menos. “Colocación promedio por día” genera el Ritmo de Colocación.
- La mejora semanal de solicitudes compara con base de tienda en ambos momentos (evita mezclar la atribución por persona).

## Corte comercial · 28 de octubre de 2026 (cierre del miércoles)

- Fuente: `Corte_28_octubre_2026_ventas_solicitudes.xlsx` (Consolidado + control). Ventas $5,822,295 · Solicitudes 2,658 (incluye 4 de Jiutepec, sin venta). Día: +$84,300 y +74 solicitudes.
- Jorobas (0449): el valor correcto es 104 solicitudes (dos reportes consecutivos y el control lo confirman); se corrigieron los cortes del 26 y 27, donde había 109 por error de captura.
- Día hábil 24 de 26 (restan viernes 30 y sábado 31).

## AVIVA BRAIN · Ventas por mes y tienda (29/10/2026)

- Barras apiladas por mes con la venta de cada tienda; desglose por tienda al pasar el cursor o tocar (monto y %). Barras en tonos de verde Aviva. Octubre con contorno de proyección al cierre (etiqueta con venta actual y proyección).
- Filtros: formato; tiendas (todas · mismas tiendas operando desde junio · abiertas antes del 15 de agosto · abiertas desde el 15 de agosto); tienda individual.
- Comparación antes (promedio mayo–julio) vs. después (septiembre y octubre proyectado), total y por tienda. Fechas de apertura en `STORE_OPEN_DATE` (hoja de Comercial; Río Blanco y Plaza Romos en abril).
- Lectura rápida automática bajo la gráfica: por tienda (cambio de pionero según `AVIVA_BRAIN_MOVEMENTS` y catálogo, mes en curso vs. meses anteriores, promedio con el pionero actual vs. el anterior, mejor mes, meses en meta de referencia y tendencia); por grupo (mayor aportación, tiendas con su mejor mes, mayor crecimiento y caída en pesos).

## AVIVA BRAIN · Productividad diaria por formato (29/10/2026)

- Solicitudes o colocación por día y formato, calculadas como diferencia entre cortes consecutivos de un día hábil (jueves de descanso; el viernes incluye lo del jueves). Se excluyen cortes parciales (16/10) y los que juntan dos días. Solicitudes sobre los mismos kioscos en ambos cortes.
- Una sola gráfica: “Día típico de la semana” (promedio de todos los días observados, acumulado entre meses), con filtros de métrica, formato, tienda y Sin EFI / Con EFI. Las fechas del EFI se registran en `EFI_PERIODS` (pendientes). Lectura rápida y tabla con meta diaria (kioscos × 4 en WM/SBA, × 3 en Sam’s; colocación = metas ÷ 26). No hay datos por hora.
- Desarrollo y crecimiento del canal: con una tienda seleccionada, la línea se divide por pionero (naranja = anterior, verde Aviva = actual) en ambas vistas, usando `brainPioneerChange()` (misma regla que la lectura rápida: movimientos + catálogo + fecha de reemplazo).
- Ventas por mes y tienda: al pasar el cursor por un bloque, la tienda se resalta en la barra y aparece fija arriba del desglose (monto, % del mes y lugar), además de marcarse en negritas en la lista. Con una tienda seleccionada, las barras usan naranja (pionero anterior) y verde Aviva (actual) con `brainPioneerChange()`.

## Desempeño · Matriz de desempeño (29/10/2026)

- Calidad de cartera por kiosco desde los archivos de incentivos (`QUALITY_HISTORY_2026`: FPD, % pagos completados, calificación A–D y multiplicador, agosto y septiembre). Actualizar con cada archivo mensual de incentivos.
- Matriz: colocación (proyección del mes vs. meta) contra calidad (FPD; corte 5%, escala raíz para abrir el rango bajo), tamaño = solicitudes por día. Cuadrantes: Referentes, Riesgo de cartera, Cuidadosos, Atención prioritaria y Sin calidad medible (sin FPD o <50% de pagos completados).
- Puntaje integral: 40% colocación (tope 150%), 40% calidad (100 − FPD×1,000), 20% productividad (tope 1.5× meta diaria). La calidad es por tienda: puede reflejar al pionero anterior si hubo cambio.
- Filtros de la matriz: mes (incluye “Promedio” de los meses disponibles; el FPD promedio usa solo meses con calidad real, sin repetir septiembre en octubre) (agosto y septiembre con cierre de los archivos de incentivos: % de meta, solicitudes ÷ días hábiles del mes y calidad del mes; octubre con proyección al corte y calidad más reciente), formato y tienda (resalta su punto y la tabla muestra su evolución mensual).

## Corte comercial · 30 de octubre de 2026 (cierre del viernes; jueves 29 sin labores)

- Fuente: `Ventas_y_solicitudes_corte_30_octubre_2026_corregido.xlsx`. Ventas $6,044,495 (+$222,200 el viernes). Solicitudes 2,667 (incluye 4 de Jiutepec): solo +9 en el día, con 36 kioscos sin cambio → captura de solicitudes probablemente no actualizada; se cargan en el acumulado, pero el viernes 30 se excluye del promedio de productividad diaria (`DAILY_REQ_EXCLUDE`).
- Día hábil 25 de 26 (resta sábado 31).

## Cierre de octubre y apertura de noviembre (01/11/2026)

- Cierre de octubre: `Cierre_octubre_2026_sumas_reales.xlsx`. Se usa la columna **Desembolsos MXN** (cierre real): $6,176,595 (WM $2,277,879 · SBA $2,838,116 · Sam’s $1,060,600) y 2,836 solicitudes (incluye 8 de Jiutepec). Corte 31/10 = día 26 de 26. Las solicitudes del 30 y 31 se excluyen del promedio diario (la captura del 30 estaba incompleta).
- Power Up HoS octubre: cierre 5 de 10 kioscos activados (50%); San Fco del Rincón 78%, Domingo Diez 65%.
- Noviembre: `metricCurrentMonth()` = '2026-11' (el tablero abre siempre en el mes vigente; meses anteriores en el selector). Sin metas de noviembre hasta recibirlas (`METRIC_MONTH_DEFAULT_GOALS['2026-11']` vacío y `FORMAL_MONTH_GOALS['2026-11']` sin registrar; `METRIC_MONTH_PROVISIONAL` marca el mes como pendiente). General y Meta Global muestran “Pendiente” y las tarjetas de ritmo muestran venta acumulada, ritmo diario y proyección en pesos, sin cálculos contra $0.

### Checklist de cambio de mes
1. Cargar el cierre del mes (desembolsos y solicitudes finales) como último corte del mes.
2. Guardar el embudo de cierre en `brainFunnelByMonth()` y la calidad del archivo de incentivos en `QUALITY_HISTORY_2026`.
3. Cambiar `metricCurrentMonth()` y registrar metas por tienda (`METRIC_MONTH_DEFAULT_GOALS`) y formales (`FORMAL_MONTH_GOALS`) del nuevo mes.
4. Crear las estructuras de cortes diarios del nuevo mes al recibir el primer corte.

## Noviembre 2026 · registro genérico de cortes (02/11/2026)

- Desde noviembre, cada corte se agrega a `MONTH_CUTS['AAAA-MM']` como `{date, sales:{'Formato|kiosco':acumulado}, req:{...}}` (tiendas ausentes = 0). Ese registro alimenta automáticamente: venta y solicitudes del mes (`metricFormatData`), registro de ventas, cortes diarios (Mesa de Riesgos, evolución, comunicados), fecha de corte por defecto, AVIVA BRAIN (mes en curso) y productividad diaria (acumulada entre meses; el día 1 cuenta desde cero).
- La atribución de octubre (Texmelucan → Miguel) aplica solo en octubre. El Power Up HoS muestra su resultado final fuera de octubre.
- Corte 01/11 (domingo): $165,800 (WM $90,500 · SBA $45,800 · Sam’s $29,500) y 96 solicitudes; 35 kioscos con actividad. Día hábil 1 de 26.
- **Para cargar un corte nuevo de noviembre basta con agregar un elemento a `MONTH_CUTS['2026-11']`.**
- Comunicado: mientras las metas del mes sean provisionales (`METRIC_MONTH_PROVISIONAL`), Lunes de Colocación y Ritmo de Colocación no muestran % de meta ni colores de cumplimiento (color neutro), omiten “A acelerar” y “Cerca de su meta”, y las tiendas sin venta aparecen como “Aún sin colocación” en gris. El Miércoles de Productividad conserva sus rangos fijos.

## Desarrollo y crecimiento del canal · filtro por ola y proyección opcional (02/11/2026)

- Casilla “Incluir proyección del mes en curso” (marcada por defecto); sin ella, el mes en curso muestra la venta real al corte.
- Filtro OLA (según el formato): muestra la línea de la ola, una línea fina por cada tienda que la conforma, la lista de sus tiendas con la venta del último mes cerrado (al tocar una se selecciona) y la tabla con la ola y sus tiendas. El filtro de tienda se limita a la ola. También aplica en la vista por mes calendario.
- Lectura de la ola (solo con una ola seleccionada y sin tienda): KPIs (tiendas, venta del último mes cerrado, cambios de pionero, meses perdidos), comparación por mes de vida contra las demás olas del formato, conclusiones automáticas (rotación, plazas con potencial demostrado, bajo volumen, pionero estable, mejor/peor tienda, calidad) y desglose por tienda (`brainWaveInsight`).
- Vista por mes calendario: eje de enero a diciembre del año en curso; opción “Agrupar por” formato u ola. Por ola, cada línea empieza en su mes de apertura con marca de inicio (círculo punteado y ▲ en la tabla). Sin mes repetido en las etiquetas. Con “Todos los formatos”, el cumplimiento se promedia tienda por tienda contra la meta de referencia de su formato.

## Distribución · Mapa de tiendas (03/11/2026)

- Primera vista de la pestaña: mapa de México (estados en SVG embebido, `MX_MAP`, a partir de un GeoJSON público simplificado) con cada kiosco ubicado por su ciudad (`STORE_COORDS`, coordenadas aproximadas).
- Punto del color del formato con ondas proporcionales a la venta del mes (más grandes y tenues = más venta); punto rojo = sin colocación en el mes. Filtros: formato, vista (México o Centro del país) y mes. Etiquetas de las tiendas con mayor venta e indicadores de tiendas abiertas, estados, colocando y sin colocación.
- No se usan logotipos de las cadenas (marcas registradas): cada formato tiene su color.
- Corte 03/11 (martes): `Desembolsos_y_solicitudes_noviembre_2026_actualizado.xlsx`. Acumulado $658,400 (WM $268,300 · SBA $324,600 · Sam’s $65,500) y 134 solicitudes. Sin corte del lunes 2: abarca dos días y queda fuera del promedio diario. Solicitudes probablemente incompletas (+38 en dos días).
- Mapa: zoom interactivo (botones + / − / ⟲, rueda del mouse, pellizco y arrastre) y accesos directos a zonas (México, Centro del país, Valle de México, Puebla-Tlaxcala, Chiapas). Al acercarse se etiquetan más tiendas (solo las visibles). El mapa toma siempre el último corte del mes.
- Metas formales de noviembre (`FORMAL_MONTH_GOALS['2026-11']`): Walmart $5,225,000 · SBA $5,085,000 · Sam’s $2,410,000 = $12,720,000. Mientras no haya metas por tienda, General, Meta Global y las tarjetas de ritmo usan la meta formal por formato (`metricStoreGoalsMissing`); los % por tienda (Mesa de Riesgos, Desempeño, comunicado) esperan las metas por tienda.
- Metas por tienda de noviembre cargadas (`METRIC_MONTH_DEFAULT_GOALS['2026-11']`, 46 kioscos, $12,720,000) y solicitudes esperadas por tienda (`METRIC_MONTH_STORE_REQ_GOALS['2026-11']`, 5,716), desde `Copia_de_Metas_Noviembre_2026.xlsx` (zonas SBA, WM y SAMS). Se retira el aviso de metas pendientes; la meta ajustada coincide con la formal.
- Mapa · MOSTRAR: Venta (color por formato, ondas por venta, rojo sin colocación), Calidad (verde FPD ≤ 5%, naranja 5–10%, rojo > 10%, gris sin calidad medible; etiqueta las de calidad regular y mala) y Venta + calidad (ondas por venta con color de calidad; círculo vacío = sin colocación). Tooltip con FPD y calificación. Calidad desde `mxQuality()` (misma regla que la Matriz de desempeño).

## Calidad · reglas oficiales (04/11/2026)

- Fuente: `Calidad_AVIVA_Guia.docx` (Capacitación Incentivos, pp. 11–19). FPD: ≤ 3% primer rango (óptimo), 3–8% intermedio, ≥ 8% último rango (`FPD_GOOD`, `FPD_BAD`). Pagos completados: % de pagos del mes con ≤ 3 días de atraso. Score base 10 con 3 meses: A ≥ 11, B > 7.5 y < 11, C ≤ 7.5; puntos Aviva tu Compra A 30 / B 15 / C 0.
- Mapa: verde ≤ 3%, naranja 3–8%, rojo ≥ 8%; tooltip con pagos completados. Matriz: corte de calidad en 8% con línea de referencia en 3%; puntaje de calidad 100 con FPD 0% y 0 con FPD ≥ 8%; recuadro “Cómo se mide la calidad”.
- Matriz por mes: octubre se calcula con su cierre real (meta y venta de octubre); “mes en curso” usa la proyección al corte; “Promedio” usa solo meses cerrados.
- Pendiente de confirmar: los archivos de agosto y septiembre traen 4 letras (A–D) con multiplicadores; la guía describe 3 categorías con puntos.
- Noviembre: “Inicio en tienda” = 01/11/2026 para las 46 tiendas (`METRIC_MONTH_START_ALL`), todas con mes completo. Octubre conserva sus fechas.

## Calculadora (04/11/2026)

- Se retiran “Ritmo esperado” y “Avance al día” de cada tarjeta (el seguimiento vive en la Mesa de Riesgos). La tarjeta y su PNG terminan en el Objetivo diario (100% y reto); los montos diarios se redondean.
- Barra al pie de cada tarjeta: “↓ PNG” y “📋 Copiar mensaje” (`calcCardMessage`): meta del mes, objetivo diario, reto y mensaje motivador (con empuje del EFI del 1 al 23 de noviembre). La barra se oculta al exportar el PNG.

## Calendario EFI · noviembre 2026 (04/11/2026)

- `isRestDay()` centraliza los descansos para todos los cálculos de días hábiles (proyecciones, Mesa de Riesgos, calculadora, productividad diaria, mensajes). Noviembre: descansos 4, 19, 20 y 26 (los jueves 5 y 12 se trabajan) = 26 días hábiles. Demás meses: jueves y 16 de septiembre.
- EFI: pretemporada 5–12, Buen Fin 13–17 (horario 11:00–20:00, extensión a 22:00 con apoyo de transporte), postemporada 18–23; Cyber Week 24 nov–9 dic. `EFI_PERIODS` = 5–23 de noviembre para el filtro “Sin EFI”. Mensaje de la calculadora con empuje del EFI del 5 al 23.

## Venta oficial por día y por hora · export de HubSpot (05/11/2026)

- `HUBSPOT_DAILY_SALES` (venta por día y kiosco, 4 abr – 5 nov 18:00, 3,249 desembolsos; cuadra con el cierre de octubre $6,176,595 y el récord del 18/10 $436,489) y `HUBSPOT_HOURLY_SALES` (venta por hora de registro y formato, septiembre a noviembre). `HUBSPOT_EXPORT_AT` marca el corte del export (el día del export puede quedar parcial).
- Productividad diaria · VISTA: “Día a día” (barras por fecha apiladas por formato, bandas y total por semana lunes–domingo, descansos, EFI, mejor día; periodo últimos 30 días o por mes; filtros de formato y tienda), “Promedio por día de la semana” (colocación con la venta oficial desde octubre; solicitudes con cortes) y “Curva por hora” (% acumulado del día por hora y formato; cuánto deberíamos llevar a cada hora para la meta y en un día típico).
- Días posteriores al export: se calculan con los cortes diarios. Para refrescar, reemplazar los tres objetos con un nuevo export (ventas-totales-por-mes-pioneros.csv).
- Solicitudes oficiales de HubSpot (`HUBSPOT_DAILY_REQ`, por día y kiosco desde abril 2026; `HUBSPOT_HOURLY_REQ`; `HUBSPOT_REQ_EXPORT_AT`), desde `solicitudes-mensuales-pioneros.csv` (octubre = 2,836, cuadra con el cierre). Los cortes de noviembre toman el mayor entre el corte y el acumulado de HubSpot (al 03/11: 348 vs. 134 del corte). Día a día y Curva por hora con selector Colocación / Solicitudes; promedio por día de la semana de solicitudes con la cifra oficial desde octubre.
- Actualización 06/11: `ventas-totales-por-mes-pioneros_1.csv` (7 oct – 5 nov 20:50, con kiosco). Se toma solo noviembre (cuadra con el resumen oficial: $1,131,900; jueves 5 = $459,500, nuevo récord). Octubre se conserva del export anterior porque el nuevo omite créditos por $53,500 (cierre oficial $6,176,595). Nuevo corte `MONTH_CUTS['2026-11']` al 05/11 con la venta acumulada por tienda; solicitudes del export oficial anterior (al 05/11 18:13).

## Mesa de Riesgos · tarjetas tácticas y vistas (06/11/2026)

- `TACTIC_CARDS` (Capacitación Tarjetas Tácticas: Walmart, Super Bodega Aurrera, Sam's Club). El mensaje de recuperación sugiere 2 tarjetas de su formato según la palanca (solicitudes → Lanza + Red; desembolso → El WhatsApp + Lanza; monto → Red + Lanza) más El Recomendado, con hora, acciones, objetivo y frase; incluye “Dónde estar” y las 3 reglas. La aprobación no se maneja como palanca (se enfoca en solicitudes de calidad).
- Filtro “Proyección menor a” de 80% a 10%, de 10 en 10. Botón ▲/▼ para plegar “Ejemplos de acompañamiento” (plegado por defecto) y “Resultados de recuperación”.
- Evolución semanal con selector de mes propio (no cambia el mes general del tablero).
- Reconocimientos: “X sueños cumplidos” (número de créditos desembolsados del mes hasta el corte, desde `HUBSPOT_DAILY_CREDITS`, conteo por tienda y día de los exports de HubSpot) bajo la venta en el podio y en cada tienda, y el total del formato en el mensaje de Slack. Octubre: 811 sueños; noviembre al 05/11: 165.
- Curva por hora con filtros de formato y tienda (`HUBSPOT_HOURLY_STORE_SALES` y `HUBSPOT_HOURLY_STORE_REQ`, distribución por hora de cada tienda desde septiembre). Una tienda se compara contra su formato; un formato contra el total. La tabla (para la meta y día típico) se calcula para la selección.
- Desempeño · Clasificación comercial: se mide al cierre de cada mes. Selector MES (por defecto el último mes cerrado; el mes vigente aparece como “en curso”). Calcula con el mes elegido sin cambiar el mes general del tablero. Octubre (cierre): A 23 · B 8 · C 7 · D 4.
- Actualización 07/11: `ventas-totales-por-mes-pioneros_c513f6.csv` (noviembre al 06/11 20:10; viernes 6 = $362,200 y 59 créditos) y `solicitudes-mensuales-pioneros_52fc90.csv` (filtro distinto al export oficial: se conserva el oficial del 1 al 4, el 5 toma el mayor por tienda y el 6 usa este archivo). Corte `MONTH_CUTS` al 06/11: $1,494,100 · 224 sueños · 658 solicitudes.
- Actualización 08/11: export al 07/11 20:10 (sábado 7 = $497,750 y 84 créditos, nuevo récord). Corte al 07/11: $1,991,850 · 308 sueños · 855 solicitudes. Script de carga reutilizable: `/tmp/merge_hub.py <ventas.csv> <solicitudes.csv> <AAAA-MM-DD>` (noviembre desde el export nuevo; solicitudes toman el mayor por tienda y día desde el 5/11).
- Mesa de Riesgos: “Evolución semanal por formato” (debajo de la evolución por tienda, mismo selector de mes): Walmart, SBA, Sam’s y total con meta, venta al corte, proyección inicial (primer corte con ≥ 3 días hábiles), proyección al último corte de cada semana (semana en curso marcada), cambio en pp, semana clave y lectura rápida (`renderFormatEvolutionCore`).
- Actualización 09/11: export al 08/11 20:50 (domingo 8 = $637,990 y 100 créditos, nuevo récord). Corte al 08/11: $2,629,840 · 408 sueños · 1,084 solicitudes.

## Calidad · archivo de riesgo (09/11/2026)

- `QUALITY_HISTORY_2026` ahora viene de `Calidad_Kioscos_v3.xlsx` (hoja df_detail, kioscos tipo Cashi = Aviva tu Compra, agosto–octubre): [FPD, % pagos completados, calificación A–D (kiosk_quality_bucket), multiplicador (n/d), primeros pagos (muestra), % straight rollers]. Las 46 tiendas cruzan por nombre + sufijo (WM, SAM, BA/SBA).
- Calidad medible con 10 o más primeros pagos (`qMeas`); `mxQuality` toma octubre y, si no es medible, septiembre o agosto. Matriz, mapa y lectura de la ola usan esta fuente. Octubre: 32 tiendas con calidad medible; mediana de FPD 8.1%.
- Mapa · MOSTRAR: “Puntos de venta” (solo ubicaciones, color e iniciales por formato WM/BA/S, sin ventas ni calidad; sin logotipos de las cadenas por ser marcas registradas) y “Venta promedio histórica” (`dmapHist`: promedio mensual desde la apertura con meses completos, sin mes de apertura, sin vacantes y sin el mes en curso; verde ≥ meta de referencia, naranja 80–99%, rojo < 80%). Distribución: filtro de formato propio en “Kioscos: promedio desde su apertura”.
- Desempeño · Clasificación: octubre cargado desde `Copia_de_Aviva_tu_Compra___Incentivos_Octubre_2026.xlsx` (`INCENTIVE_HISTORY_2026[key].oct`, 43 tiendas). La tabla muestra solo meses cerrados (agosto, septiembre y octubre: venta, % de meta e incentivo pagado) y termina en el Nivel del mes elegido. Se retiraron el bloque “Octubre · corte”, la proyección y el incentivo estimado.
- Matriz de desempeño: solo meses cerrados (agosto, septiembre, octubre y Promedio). Calidad de respaldo `QUALITY_INC_2026` (archivos de incentivos agosto–octubre) cuando el archivo de riesgo no tiene muestra suficiente y hay pagos registrados; se marca con *. Con una tienda filtrada se muestra solo su trayectoria mes a mes en los cuadrantes y un resumen (mejoró/empeoró en colocación y FPD).
- Actualización 10/11: corte al 09/11 (lunes 9 = $83,000 y 12 créditos; incidencia en la generación de contratos, sin desembolsos desde las 13:10). El 9/11 se excluye de promedios por día de la semana (`DAILY_EXCLUDE`). Mes: $2,712,840 · 420 sueños · 1,179 solicitudes.
- Chalco (0023): Karla Lizbeth García ingresó el 07/07/2026 (antes figuraba la apertura de la tienda, 2024-05-24, como inicio). Movimiento registrado en `AVIVA_BRAIN_MOVEMENTS` (pionero anterior hasta el 06/07).
- Actualización 12/11: corte al 11/11 (martes 10 = $510,680 y 90 créditos, recuperación tras la incidencia; miércoles 11 = $379,100 y 64). Mes: $3,602,620 · 574 sueños · 1,523 solicitudes. El 9/11 sigue excluido de promedios.
- 12/11: Los Pinos Zaragoza (0408) vacante desde el 12/11 por renuncia de Esteban Huerta (`metricCoverageState`, solo desde noviembre). Hospital General: tablet resuelta, debe generar desde el 12/11.
- Mesa de Riesgos (noviembre): proyección con el plan del EFI (`planDayWeight`, `planShare`): peso por día = promedio de su día de la semana en octubre × intensidad de la etapa (pretemporada 1.0, Buen Fin 1.5, 18/11 0.9, postemporada 0.8, 24/11 1.0, Tech Week 0.9). Proyección = venta ÷ avance esperado del plan. Aplica también a la evolución semanal por tienda y por formato. Otros meses siguen lineales.
- Mesa de Riesgos: embudo de noviembre `STORE_FUNNEL_202611` (Resumen_Mensual_Kioscos_SAMS_SBA_WM.xlsx, al 11/11) y referencia por formato `FORMAT_REAL_RATES_202611`. El embudo se usa si su fecha está a 3 días o menos del corte. La aprobación ya no es palanca; quedan solicitudes, cerrar aprobados (desembolso) y monto. Al 11/11: 247 aprobados sin desembolsar (70% de desembolso).
- 12/11 · Mesa de Riesgos revisada: (1) el ajuste por persona de octubre (`OCT_PERSON_ATTRIBUTION_20261019`) solo aplica en octubre (causaba proyecciones negativas en noviembre, p. ej. Texmelucan); (2) el cambio diario y semanal usan el mismo método que la ficha (plan del EFI) y el mes correcto; (3) mensaje corto `riskShortMessage`: avance y proyección, ayer (venta, sueños, solicitudes), meta de hoy según el plan (venta, sueños y solicitudes con su embudo), prioridad según su palanca y 3 tarjetas en una línea cada una.
- Actualización 14/11: corte al 13/11 (jueves 12 = $405,600 y 69 créditos; viernes 13, primer día del Buen Fin = $490,400 y 83). Sábado 14 parcial (12:20). Mes al 13/11: $4,498,620 · proyección con plan 79.4%.
- Reconocimientos: del 5 al 18 de noviembre de 2026, el criterio “Top 3 · Colocación” se presenta como “Despegue EFI · Avance Buen Fin” (imagen, subtítulo, archivo y mensaje con el bloque de lo que falta en el Buen Fin); desde el 19 vuelve a “Lunes de Colocación” (`commsEFIWindow`). La opción “Despegue EFI · Avance Buen Fin” sigue disponible aparte.
- Actualización 15/11: corte al 14/11 (sábado 14 = $831,800 y 126 créditos, nuevo récord; Chalco $112,700 y 18 créditos en un día). Domingo 15 parcial (15:10, $332,480). Mes al 14/11: $5,330,420 · proyección con plan 83.6% (SBA 106.9% · Walmart 72.5% · Sam’s 58.5%).
- Reconocimientos: comunicado “Sueños cumplidos por formato” (`renderDreams`, `dreamsMessage`): imagen con los 3 formatos (barra = % de meta, color = proyección con el plan, sueños cumplidos, brecha), total del canal, Avi y mensaje de Slack. Se actualiza con cada corte.
- Reconocimientos (colocación, por formato): el podio se reemplaza por el banner de sueños del formato (`dreamsFormatBanner`: sueños cumplidos, % de meta, colocación, proyección y brecha) y el ranking muestra todas las tiendas desde el lugar 1 (“Ranking de tiendas”). Se retiró el panel con los 3 formatos juntos. Productividad conserva su podio.
- Actualización 16/11: corte al 15/11 (domingo 15 = $904,580 y 143 créditos, nuevo récord). Mes: $6,235,000 (49%) · 995 sueños · proyección con plan 85.2%.
- 16/11: nuevo kiosco de cobertura especial #0496 Perote Estadio (SBA, Veracruz), solicitado por Walmart para el EFI, sin meta (`SPECIAL_KIOSKS`). Aparece en el ranking de SBA como “Cobertura EFI · sin meta”, en el mapa y no entra a metas, Mesa de Riesgos ni calculadora. En Desempeño, el panel del Power Up HoS se reemplaza por “Perote Estadio · ¿vale la pena un promotor?” (volumen, conversión, venta y potencial contra SBA y el escalón de $125,000).
- Perote Estadio: venta reportada manualmente (`SPECIAL_KIOSK_MANUAL`: 14/11 $22,400 · 15/11 $26,000 · 16/11 $4,400 parcial = $52,800), porque el export de HubSpot no la trae con el kiosco #0496. Se muestra en su panel y en su fila del ranking (sueños estimados con el monto de SBA); no se suma a los totales del canal.
- Actualización 17/11: corte al 16/11 (lunes 16 = $734,190 y 121 créditos). Perote (#0496) ya aparece con su kiosco en HubSpot (14/11 $22,400 · 15/11 $26,000 · 16/11 $30,800); se retira el dato manual. Mes: $7,017,590 · 1,125 sueños (se cruzaron los 1,000) · proyección con plan 87.8%.
- Entorno: el script de carga quedó en `/home/claude/tools/merge_hub.py` (se recrea si el contenedor se reinicia). Pruebas con jsdom (`/home/claude/shot/probe.js`), porque la descarga del navegador de puppeteer está bloqueada por la red.
- 17/11: embudo de noviembre actualizado al 16/11 (`Reporte_productividad_Walmart_SBA_Sams.xlsx`: productividad, aprobación, aprobados, desembolso, créditos, monto y venta por kiosco). Canal: 1,509 aprobados, 1,107 créditos (73.4% de desembolso), 402 aprobados pendientes.
- Actualización 18/11: corte al 17/11 (martes 17, último día del Buen Fin = $474,200 y 80 créditos). Buen Fin 13–17: $3,483,570 y 562 sueños. Mes: $7,491,790 (58.9%) · 1,205 sueños · proyección con plan 86.2%. El 17/11, 12 tiendas sin venta (la mayoría sin solicitudes).
- Actualización 21/11: corte al 20/11 (miércoles 18, cierre del EFI = $160,900 y 27 créditos; 19 y 20 descansos). EFI (5–18): Walmart $2.33 MM · 356 sueños; SBA $3.76 MM · 644; Sam’s $881,300 · 142. Mes: $7,671,290 (60.3%) · 1,235 sueños · proyección con plan 85.4%. Desde el 19/11 los comunicados vuelven a “Lunes de Colocación”.
- Actualización 22/11: corte al 21/11 (sábado 21, arranque de la postemporada = $170,200 y 32 créditos; 23 tiendas sin venta). Mes: $7,841,490 (61.6%) · 1,267 sueños · proyección con plan 83.8% (SBA 110% · Walmart 69% · Sam’s 55%).
- Actualización 23/11 (Lunes de Colocación): corte al 22/11 (domingo 22 = $318,400 y 55 créditos). Mes: $8,159,890 (64.2%) · 1,322 sueños · proyección con plan 82.7% (SBA 110.2% · Walmart 68.6% · Sam’s 55.4%). Chalco: 103 sueños en el mes.
- Actualización 24/11: corte al 23/11 (lunes 23 = $162,800 y 29 créditos; 13 tiendas sin solicitudes). Mes: $8,322,690 · 1,351 sueños · proyección con plan 80.6% (SBA 106.3% · Walmart 67.2% · Sam’s 55.0%). Quedan 6 días hábiles (Tech Week desde el 24).
- 25/11: corte al 24/11 (martes 24 = $146,700 y 28 créditos). Comunicados: “Los que más subieron” solo incluye mejoras reales (al menos una décima ya redondeada) y los kioscos especiales (Perote) no entran al mensaje.
- 25/11: Alfredo del Mazo (Sam’s, 0445) vacante en noviembre por baja de Javier Cruz (última actividad 15/11). Sale del podio y de la Mesa de Riesgos; aparece como vacante en el ranking y en el mensaje.
- 26/11: nueva pestaña "11 · Recuperación Calidad". Grupo fijo: tiendas con calificación C o D en octubre (archivo de riesgos): 10 tiendas (7 SBA, 2 Sam's, 1 Walmart). Muestra agosto a febrero; los meses nuevos se agregan en QUALITY_HISTORY_2026[id][mes]. Fecha del curso en QUALITY_RECOVERY.course (y por tienda en QUALITY_RECOVERY.byStore). Estado contra octubre: Recuperada (A/B), Mejorando (FPD −2 pts), Empeoró (+2 pts), Sin cambio; meses con menos de 10 créditos no cuentan.

## Fuente HubSpot (conector) · regla validada el 26/11/2026
Replica el dashboard "Aviva tu Compra · Pioneros" (y sus vistas SBA, Walmart y Sam's):
- Objeto DEAL, pipeline 890269050, etapa `dealstage = 1341580187` (Desembolso).
- Fecha de venta: `closedate` convertida a hora de México (UTC−6). Un día D va de D 06:00 UTC a D+1 06:00 UTC. No usar `fecha_de_desembolso` (viene vacía en muchos créditos).
- Monto: `amount_in_home_currency`. Tienda: propiedad `kiosco` (las 47 etiquetas de Pioneros, por ejemplo "#0023 - CHA BA", "#0413 - PCH SBA", "#0446 - TUL SAM").
- Primer crédito = toda solicitud nueva hecha en el kiosco, aunque el cliente ya haya tenido créditos (por ejemplo, "4º Crédito" sin flujo de renovación). Se excluyen las renovaciones: `camino_de_renovacion` con valor (y `aos_session_renewal_link` con valor), que son del equipo de renovaciones.
- Validación: 23/11 = 29 créditos y $162,800 (33 en HubSpot menos 4 renovaciones); 24/11 = 28 créditos y $146,700 (26 de "1º Crédito" más 2 solicitudes nuevas de clientes recurrentes). Coincidencia exacta de montos y horas (a 10 minutos) contra el export.

### Actualización de la regla (26/11/2026, validación del mes)
- Venta = etapas **Desembolso (1341580187) + Pagado (1341580189)**. Un crédito liquidado sigue siendo venta. **No cuentan**: Cancelado (1341580192), Precancelación (1341580191), Error en desembolso, ni etapas previas.
- Leer **el mes completo en cada actualización** (instrucción del usuario: "actualiza nuestro sitio web"), para que las cancelaciones de días anteriores salgan de la venta.
- Consulta de ventas: `GROUP BY kiosco, DATE_TRUNC(closedate,'DAY')` con `closedate >= 'AAAA-MM-01'`; ignorar los grupos con fecha fuera del mes. No usar `closedate = 'AAAA-MM-DD'` (usa otra zona horaria y desordena las tiendas por día).
- Filtro de kioscos: `kiosco LIKE '%SBA%' OR '%WM%' OR '%SAM%'` más los 8 con etiqueta "BA": #0023 - CHA BA, #0274 - TUX BA, #0275 TUL - BA, #0276 IXM - BA, #0277 HUA BA, #0278 TLX BA, #0279 RIB - BA, #0414 - ATL BA. Excluir renovaciones con `camino_de_renovacion IS NULL`.
- Solicitudes: `createdate` del pipeline 890269050, mismos kioscos, sin renovaciones (cuentan todas las etapas, incluidas rechazadas). Validado por tienda: 23/11 = 95 y 24/11 = 85, exactos.
- Validación de ventas del 1 al 24/11: 23 de 24 días exactos; total HubSpot $8,474,390 contra $8,469,390 del export (+1 crédito de $5,000 el 11/11, pendiente de identificar).

### Embudo en vivo desde HubSpot (27/11/2026)
- Reemplaza el archivo de embudo. Se carga con `tools/merge_funnel.py <mes.txt> <ultimas72h.txt> <AAAA-MM-DD>` (acepta el TSV tal cual lo devuelve HubSpot o el formato compacto id|etapa|conteo|monto; datos del 27/11 en /home/claude/data).
- Consultas (pipeline 890269050, sin `camino_de_renovacion`, mismos 47 kioscos): `SELECT kiosco, dealstage, COUNT(*), SUM(amount_in_home_currency) ... WHERE createdate >= '<1° del mes>' GROUP BY kiosco, dealstage` (mes) y la misma con `createdate >= '<hoy − 3 días>'` (últimas 72 h). Máximo 50 grupos de filtro: no combinar filtros de etapa con los de kiosco.
- Fila por tienda: [tasa de aprobación, aprobados, desembolsados (Desembolso + Pagado), venta, recientes sin desembolsar, monto reciente, pendientes del mes, monto pendiente]. Aprobado = todo menos Rechazado, Preaprobación y etapas de renovación. Pendiente = etapas Aprobado, Ajuste de oferta, Carga de documentos, Documentos en verificación/verificados, Corregir documentos, Contrato (enviado/firmado), Firma revisada, Tesorería, Preparando desembolso y Error en desembolso.
- Tablero: panel "📞 Aprobados por recuperar" en la Mesa de Riesgos; la ficha, el mensaje y la palanca de cada tienda mencionan cuántos son de las últimas 72 h. No se publican nombres ni teléfonos de clientes (sitio público).
- Calidad (FPD) NO sale de HubSpot: los campos del primer pago (monto pagado, fecha real, atraso) vienen vacíos; sigue viniendo del archivo de riesgos que carga el usuario.
- Validación 27/11: totales por etapa de la transcripción = HubSpot (excepto 1 rechazado de $5,000 llegado entre consultas). Contra el archivo del 16/11: Santín exacto (0.77 · 27 · 22 · $166,000), resto dentro de 0 a 9 créditos.

## Procedimiento "actualiza nuestro sitio web" (HubSpot, desde 27/11/2026)
1. **Ventas del mes completo**: `SELECT DATE_TRUNC(closedate,'DAY'), COUNT(*), SUM(amount_in_home_currency)` con etapas Desembolso + Pagado, sin renovaciones, `closedate >= '<1° del mes>'`. Comparar contra los totales diarios del tablero: solo se corrigen los días que difieran (cancelaciones o créditos nuevos). Para ver tienda por día usar `GROUP BY kiosco, DATE_TRUNC(closedate,'DAY')` con un rango de fechas `>= / <=`.
2. **Solicitudes**: totales por día (`DATE_TRUNC(createdate,'DAY')`) para detectar cambios y `GROUP BY kiosco, DATE_TRUNC(createdate,'DAY')` para los días nuevos (pipeline 890269050, sin renovaciones).
3. **Horas de los créditos nuevos**: `search_crm_objects` con filtros `kiosco IN (...)`, `dealstage IN (D,P)` y `closedate BETWEEN`. La consulta SQL por registros devuelve filas incompletas: no usarla.
4. Armar el parche JSON (formato en `tools/hub_apply.py`) y aplicarlo: `python3 tools/hub_apply.py parche.json`. Recalcula los cortes acumulados del mes completo (MONTH_CUTS).
5. **Embudo**: `tools/merge_funnel.py` (ver sección anterior).
6. Correr la prueba con jsdom, commit, push a main, copiar a outputs y publicar el artifact.
- Trampas: (a) una consulta SQL idéntica devuelve el resultado en caché; cambiar el `LIMIT` para forzar datos nuevos. (b) `closedate = 'AAAA-MM-DD'` agrupa por kiosco con otra frontera de día que `DATE_TRUNC`; usar siempre `DATE_TRUNC`. (c) Máximo 50 grupos de filtro: no combinar varios filtros OR de etapa con los de kiosco.
- Corte oficial = último día hábil completo. Días de descanso (26/11) y el día en curso no son corte.

### Actualización 27/11/2026
- Corte 25/11 (miércoles): $8,498,390 (66.8% de $12,720,000) y 1,385 sueños. SBA $4,518,190 (88.9%), Walmart $2,869,400 (54.9%), Sam’s $1,110,800 (46.1%).
- Cambios en días anteriores: 11/11 +1 crédito de $5,000 de Santín (0443); 25/11 completo (5 créditos, $24,000, 42 solicitudes); 26/11 descanso (1 solicitud). Los cortes acumulados del mes se recalcularon (Perote 0496 ya aparece en los cortes del 14 y 15).
- Miércoles 25: 42 solicitudes y 5 créditos en Pioneros (−51% y −82% vs. martes 24); toda la red de Aviva bajó 31% en solicitudes. Con eso, 17 de 21 tiendas en riesgo salen “sin colocación ni solicitudes” en el mensaje.
- Embudo al 27/11: 426 aprobados pendientes del mes ($3,163,890) y 17 de las últimas 72 horas ($159,000) en 11 tiendas.
- Diferencias menores sin corregir: solicitudes del 9 (+1) y del 11 (+2) en HubSpot contra el tablero.

### Reconocimientos: filtro por día y "Ranking general al momento" (27/11/2026)
- Nuevo filtro **DÍA DEL COMUNICADO** (por defecto "Hoy · automático"): lunes → Lunes de Colocación, miércoles → Miércoles de Productividad, cualquier otro día → Ranking general al momento. Se puede forzar cualquier opción; el criterio sigue editable.
- Nuevo criterio **Ranking general · al momento** (`recognitionMetric=general`): usa la colocación acumulada del mes (igual que Colocación) pero con título neutro, sin comparar contra la semana anterior ("Así nos fue esta semana", "Los que más colocaron", "Sin colocación nueva"), con los días hábiles que quedan y un cierre de impulso. Imagen: `Ranking_General_<formato>_<corte>.png`.
- El texto del mensaje excluye los kioscos de cobertura (Perote); la imagen sí los muestra, por lo que el total de la imagen puede ser mayor que el del texto.

### Recuperación Calidad v2 (27/11/2026)
- Ahora lista **todas las tiendas con calificación** (46; Perote no tiene). Filtros: Formato, Tienda, Calificación del último mes (A/B/C/D) y Mostrar (todas, por recuperar o en A/B). "Por recuperar" = C o D en el último mes medido; el grupo del curso sigue siendo el de C o D en octubre (estado contra octubre). Las tiendas que caen a C o D fuera del grupo salen como "Nueva alerta".
- Debajo de cada mes: colocación y % de meta (historial de incentivos; noviembre al corte). Meses sin créditos medidos: "Sin muestra"; meses sin archivo: "Pendiente".

### Actualización 28/11/2026 (corte viernes 27)
- Ventas del mes completo revisadas: ningún día anterior cambió (sin cancelaciones). Viernes 27: 20 créditos, $100,300 y 68 solicitudes (miércoles 25: 5, $24,000 y 42). Sábado 28 aún sin cierre: no es corte.
- Acumulado al 27: $8,598,690 (67.6% de $12,720,000) y 1,405 sueños. SBA $4,570,290 (89.9%), Walmart $2,895,600 (55.4%), Sam’s $1,132,800 (47.0%). Quedan 3 días hábiles (28, 29 y 30).
- Embudo al 28/11 (9:45): 428 aprobados pendientes del mes ($3,180,890) y 14 de las últimas 72 horas, desde el 25/11 ($126,000), en 9 tiendas. Totales por etapa idénticos a HubSpot.
- merge_funnel.py acepta la fecha de inicio de las 72 horas: `merge_funnel.py mes.txt 72h.txt <corte> [desde] [index.html]`.
- Mesa de Riesgos: 23 tiendas en riesgo (21 antes), proyección promedio 49.5%.

### Actualización 29/11/2026 (corte sábado 28)
- Ventas del mes completo revisadas: ningún día anterior cambió. Sábado 28: 30 créditos, $191,500 y 70 solicitudes. Domingo 29 aún sin cierre: no es corte.
- Acumulado al 28: $8,790,190 (69.1% de $12,720,000) y 1,435 sueños. SBA $4,674,790 (91.9%), Walmart $2,959,600 (56.6%), Sam’s $1,155,800 (48.0%). Quedan 2 días hábiles (29 y 30).
- Proyección de cierre: plan 74.8%, ritmo reciente 72.1%, lineal 74.9%. SBA 95.7% a 99.5%; Walmart 59.0% a 61.3%; Sam’s 50.9% a 51.9%.
- Embudo al 29/11 (10:00): 435 aprobados pendientes del mes ($3,226,190) y 14 de las últimas 72 horas, desde el 26/11 ($99,300), en 11 tiendas. Totales por etapa idénticos a HubSpot.
- Mesa de Riesgos: 24 tiendas en riesgo (23 antes), proyección promedio 50.0%.

### Actualización 30/11/2026 (corte domingo 29, último día del mes)
- Ventas del mes completo revisadas: ningún día anterior cambió. Domingo 29: 24 créditos, $163,500 y 89 solicitudes (todos los créditos del día nacieron el mismo día, sin recuperados). Lunes 30 (Cyber Monday, último día) aún sin cierre: no es corte.
- Acumulado al 29: $8,953,690 (70.4% de $12,720,000) y 1,459 sueños. SBA $4,789,790 (94.2%), Walmart $2,985,100 (57.1%), Sam’s $1,178,800 (48.9%). Para el 100% hoy faltan $295,210 en SBA, $2,239,900 en Walmart y $1,231,200 en Sam’s.
- Proyección de cierre (1 día restante): plan 72.7%, ritmo reciente 71.4%. SBA 95.6% a 97.3%; Walmart 57.8% a 59.0%; Sam’s 49.9% a 50.5%.
- Embudo al 30/11 (9:00): 444 aprobados pendientes del mes ($3,295,190) y 23 de las últimas 72 horas, desde el 27/11 ($168,300), en 15 tiendas. Totales por etapa idénticos a HubSpot.
- Mesa de Riesgos: 26 tiendas en riesgo (24 antes), proyección promedio 51.2%.
- 30/11: corregido el apellido de la pionera de Chalco: Karla Lizbeth García Jara (antes figuraba Gracia).

### Rendimiento (30/11/2026)
- Causa de la lentitud: `monthCutsNorm` recalculaba el mes completo miles de veces (la gráfica de evolución por tienda llamaba `evoProjAt` ~1,200 veces, cada una repetía el cálculo). Crecía con cada día nuevo cargado.
- Arreglo: `monthCutsNorm` guarda su resultado por mes (`_MCN_CACHE`). MONTH_CUTS no cambia en tiempo de ejecución. Mesa de Riesgos pasó de ~28.9 s a ~0.7 s en la simulación; Evolución histórica de 2.4 s a 0.4 s; Recuperación Calidad de 2.1 s a 0.2 s. Salida idéntica en todas las vistas (huella de texto antes y después).
- Pendiente opcional: comprimir las 21 imágenes embebidas (~536 KB de 1.56 MB) para acelerar la primera carga.

### Cambios del equipo (30/11/2026)
- Ixmiquilpan Cardonal (0276, SBA): baja el 27/11; ingresa Alfredo Eslava Hernandez el 28/11 (antes Growth Partner). Se actualizó STORE_MASTER (nombre e ingreso) y el movimiento de la tienda.
- Vacantes en Noviembre: Los Pinos (0408, desde 12/11), Alfredo del Mazo (0445, desde 16/11) y Jorobas (0449, desde 24/11; fecha exacta por confirmar, última actividad 23/11). Reglas en `vacantFromMonth()`.
- Programados: Comitán (0410, baja el 01/12; vacante a partir de diciembre) y Tecámac WM (0448, ingresa Rafael Cesar Rueda Zavala el 01/12; el promotor actual lo capacita y pasa a Aviva tu Negocio). Pendiente: Atlixco (0414), renuncia presentada; continúa en tienda hasta tener reemplazo.
- La pestaña Vacantes ahora se arma sola con las tiendas vacantes del mes y muestra el panel "Cambios del equipo" con la agenda de ingreso de Tecámac WM (`AVIVA_TEAM_CHANGES`, `AVIVA_ONBOARDING_0448`).
- No se registran motivos de baja en el sitio ni en este repositorio (el sitio es público).
- Pendiente al 01/12: cambiar el nombre en STORE_MASTER de 0448 (Rafael Cesar Rueda Zavala) y activar la vacante de 0410.

### Pestaña "12 · Kioscos · mes actual" (30/11/2026)
- Vista del avance de cada kiosco al corte vigente. Arriba: totales y, por formato, KPIs (colocación total, % de avance, solicitudes, proyección, productividad promedio y colocación promedio por día), barra por nivel (0 a 79%, 80% a 100%, 101% o más) y frase lista para compartir ("Hoy en el equipo de X somos N tiendas, n operando…"). Los chips de nivel filtran las fichas.
- Clasificación por **proyección al cierre** (plan) o por **avance actual** (selector). "100% o más" cuenta el porcentaje redondeado ≥ 100. Perote (cobertura EFI) no tiene meta: no entra a los niveles. Las vacantes aparecen atenuadas y no cuentan como "operando".
- Fichas de 3 por fila con el estilo de las fichas por formato: avance, colocación, sueños y ticket, solicitudes, productividad (solicitudes por día), colocación por día, proyección, brecha y "qué necesita". Botones: ↓ PNG (html2canvas, igual que las demás fichas), ⛶ Ampliar (con gráfica diaria y embudo; Esc cierra) y 📋 Copiar mensaje de avance (tono según nivel).
- Filtros: formato, tienda (ignora el nivel si se elige una), nivel, base de clasificación y orden. Metas de formato desde `FORMAL_MONTH_GOALS`.
- Nota: el detalle de sueños y solicitudes diarias existe desde noviembre 2026.

### Kioscos · mes actual v2 (30/11/2026)
- Las fichas en cuadrícula pasaron a **lista + tarjeta**: a la izquierda una lista compacta (kiosco, avance, proyección, colocación, solicitudes y sueños; se ordena tocando los encabezados) y a la derecha la tarjeta del kiosco seleccionado, con ↓ PNG, ⛶ Ampliar y mensaje de avance. La tarjeta muestra de inicio la gráfica diaria y el embudo.
- **Todos los filtros afectan todo**: con un formato seleccionado se ve solo el resumen y la lista de ese formato (sin la barra de total de los 3); con una tienda seleccionada se ve solo esa tienda y su tarjeta; el nivel filtra la lista. Elegir una tienda ignora el filtro de nivel.

### Kioscos: niveles acumulados y simulación de bono (30/11/2026)
- Nuevos niveles: "80% o más" y "100% o más" (selector Nivel y chips del resumen). Todos los niveles se calculan con el valor a 1 decimal, igual que se muestra (bajo < 80.0; medio 80.0 a 100.9; alto ≥ 101.0).
- **Simulación de bono** (panel arriba y columna "Bono" en la lista, filtro "Bono (simulación)" y bloque en la tarjeta): llegar al 80% o más de la meta (según proyección al cierre o avance actual) y calidad buena. Se usa el esquema `INCENTIVE_SCHEME_2026` del tablero: calidad A ×1.15, B ×1, C ×0.6 (bono reducido), D ×0 (sin bono), y porcentaje por categoría y tramo. Calidad = última calificación disponible en `QUALITY_HISTORY_2026` (hoy octubre; se actualiza sola al cargar noviembre). No incluye el candado de solicitudes.
- Casos "por confirmar" (`KIO_REVIEW`): Ixmiquilpan Cardonal (cambio de pionero el 28/11), Atlixco (renuncia presentada) y Comitán (baja el 01/12).
- Resultado al corte del 29/11: proyección, 12 tiendas con bono completo, 2 reducido (C), 1 sin bono por calidad (D), 2 por confirmar y 26 por debajo del 80% (43 con meta; estimado MX$ 92,451). Con el avance actual: 11 completo.

### Cierre de noviembre y Kick Off (01/12/2026)
- Cierre de noviembre cargado desde HubSpot (corte 30/11): lunes 30 = 28 créditos, $177,890 y 81 solicitudes. Mes completo: $9,131,580 (71.8% de $12,720,000), 1,487 sueños y 4,212 solicitudes. SBA $4,887,990 (96.1%), Walmart $3,026,790 (57.9%), Sam’s $1,216,800 (50.5%). Frente a octubre (archivo de incentivos): +48%. 1,000 sueños alcanzados el 15/11; Buen Fin (13 al 17/11) = 38% del mes.
- Aprobados al cierre del mes (etapas): 452 pendientes ($3.38 MM); 4 recuperados del 27 al 30/11 ($21,700). El embudo por tienda sigue con corte del 30/11 a las 9:00.
- Deck del Kick Off de diciembre: generador en `tools/kickoff` (pptxgenjs; datos en `data/deck_data.json` y `data/deck_extra.json`).

### Actualización 01/12/2026 (10:11): embudo y etiqueta de actualización
- Embudo de aprobados recalculado con corte 01/12 (cohorte de solicitudes creadas en noviembre; ventana reciente desde el 28/11): 451 pendientes del mes ($3,369,190) y 29 recientes ($229,300). Se reconstruyó `tools/merge_funnel.py`: tasa = aprobados / (aprobados + rechazados); aprobados = todas las etapas salvo Rechazado y Renovación enviada; desembolsados y venta = Desembolso + Pagado; pendientes = Aprobado, Carga de documentos, Documentos verificados, Preparando desembolso y Error en desembolso.
- Nueva etiqueta visible en el encabezado de Métricas operativas ("Actualizado el …") para confirmar de un vistazo qué versión se está viendo. Se edita en cada actualización (`id="dataStamp"`).
- Ventas y solicitudes siguen en el cierre de noviembre (corte 30/11). Los cambios de equipo del 01/12 (Rafael en Tecámac WM) se aplican a STORE_MASTER cuando Marco Tulio termine de capacitarlo.

### Teziutlán y Perote Estadio (01/12/2026)
- Teziutlán (SBA, nueva tienda) se activa el 02/12/2026. Registrada en `AVIVA_TEAM_CHANGES` como programada, sin código de kiosco todavía: se agrega a `STORE_MASTER` cuando se tenga el código y el pionero.
- Perote Estadio (0496) sigue con cobertura EFI; se busca pionero para su estadía permanente (registrado como pendiente).
- Teziutlán: código de kiosco 1143, la cubre Ruben Armando Alvarez Mendoza, activación 02/12/2026. Pendiente para el arranque de diciembre: agregar a `STORE_MASTER` la fila `["1143","Puebla","SBA","","Teziutlán","2026-12-02","Ruben Armando Alvarez Mendoza"]` junto con su meta (no se agrega antes para no mostrar una tienda en ceros dentro de los números de noviembre; el tablero no distingue tiendas futuras). Agregar también la etiqueta del kiosco en la consulta de HubSpot/CRM Aviva cuando se conozca.

### Desarrollo y Crecimiento del Canal: nombres de columnas (01/12/2026)
- "% de la meta" en las tablas de olas se calculaba contra `BRAIN_META_REF` (meta de referencia por formato y tienda: Walmart $125,000, SBA $120,000, Sam’s $100,000), no contra la meta real de cada tienda ni contra su ola. Se renombró a "% de la meta de referencia" (con nota emergente) y "Diferencia vs ola" a "% vs promedio de su ola".
- Pendiente de revisar: la referencia es menor que las metas reales actuales; el promedio de la ola excluye meses con venta en cero (vacantes), lo que lo sobrestima; las olas de una sola tienda se comparan contra sí mismas.

### Scripts de carga de HubSpot guardados en el repositorio (02/12/2026)
- `tools/hub_apply.py`, `tools/merge_funnel.py`, `tools/consultas_hubspot.sql` y `tools/LEEME_Procedimiento.md` (receta completa: reglas, consultas, parche JSON, embudo y trampas). Antes vivían fuera del repositorio y se perdieron en un reinicio del entorno; `hub_apply.py` se reconstruyó y se validó: al reaplicar un parche vacío, los 23 cortes de noviembre y las 4 tablas diarias salen idénticos.

## Diciembre 2026 (carga del 3 dic)
- **Metas** (archivo `Metas Diciembre 2026 · Aviva tu Compra Pioneros`): meta formal por formato Walmart $1,955,000 · SBA $3,565,000 · Sam’s $855,000 = **$6,375,000** (42 kioscos incluidos; Izúcar 0415 se queda en $195,000 como trae el archivo). `FORMAL_MONTH_GOALS['2026-12']` guarda la formal; `METRIC_MONTH_DEFAULT_GOALS['2026-12']` las metas por tienda (la meta “general” es la suma de estas y cambia con los movimientos internos). `METRIC_MONTH_POTENTIAL_GOALS` guarda la meta completa de las 47 tiendas para prorratear.
- **Vacantes de diciembre** (meta incluida = 0): Los Pinos Zaragoza 0408, Comitán WM 0410, Atlixco 0414, Alfredo del Mazo 0445 y Jorobas 0449. Perote Estadio 0496 ya no es “cobertura especial” desde diciembre; su meta de $175,000 pasó a Teziutlán.
- **Días laborables**: diciembre tiene 25 (no se cuentan los jueves ni el viernes 25 de diciembre).
- **Teziutlán** = kiosco **#0486 · TEZ SBA** (tienda 1143), abre el 2/dic con Ruben Armando Alvarez Mendoza. Vive en `STORE_MASTER_EXTRA` y solo aparece en meses desde diciembre (no altera noviembre ni octubre). Meta asignada por Noel el 3/dic: **$175,000** (la que tenía Perote). **Perote Estadio 0496 queda sin meta por el momento** (no cuenta como tienda activa en los promedios); la meta formal de SBA no cambia por este movimiento.
- **Metas de solicitudes** de diciembre (derivadas, no vienen en el archivo): meta de la tienda ÷ (ticket × conversión de sep–nov del formato).
- **Corrección en Metas por formato**: la fecha de ingreso (y cobertura/meta capturadas) ya no se pisan con los valores por defecto del mes. Al capturar una fecha, la tienda pasa a “Ingreso durante el mes”, los días laborables se recalculan y la **meta se prorratea** (meta completa × días laborables restantes ÷ días laborables del mes, redondeada a $5,000). La pestaña General toma esa meta; la formal no cambia. Ejemplo: Atlixco con ingreso el 10/dic = 17 de 25 días → $65,000.
- Fichas de meta (General/Global): en cierre de mes dicen “¿Qué nos faltó…?” y las solicitudes/ventas por tienda y día salen de la meta, el ticket y la conversión de los últimos 3 meses.
- Datos cargados: 1 dic (12 créditos · $48,100 · 63 solicitudes) y 2 dic (23 · $126,300 · 75). Mes vigente: diciembre.

## Incentivos y calidad de noviembre 2026 (6/12/2026)
- Fuente: `Incentivos_Noviembre_2026___Aviva_tu_Compra.xlsx` (45 tiendas). Cargado a `INCENTIVE_HISTORY_2026[...].nov` (incluye `rr/rg/rx` = tasa de renovación, calificación y multiplicador; `bo` = bono mensual) y `QUALITY_INC_2026[código].nov` = [FPD, completados, calif., mult.].
- % de meta del archivo es sobre Meta Ajustada (80% de la meta); la Matriz usa venta/meta completa para noviembre.
- No hay archivo de riesgo de noviembre: `QUALITY_HISTORY_2026` no tiene `nov`; la calidad de nov sale del archivo de incentivos (`qIncFor`, `kioGrade`, `mxQuality` priorizan nov).
- Vistas conectadas: Desempeño (columna Noviembre y resumen), Prioridad de contratación, Matriz (chip Noviembre, promedio, calificaciones ago–nov), Recuperación de calidad (`qrSales`).
- Sin columna de Premio Ligas en noviembre.

## 7/12/2026 · Los Pinos Zaragoza (0408) cubierta
- Ingresa **Lucero Pérez López** el 06/12/2026 (primer día en tienda). Vacante desde el 12/11 (baja de Esteban Huerta). Se agrega a `coverageOverrides` (`startDate 2026-12-06`), `STORE_MASTER` y `AVIVA_TEAM_CHANGES`; `metricCoverageState` ya no la marca vacante desde diciembre (noviembre sigue como vacante). Días vacante: 24.

### Actualización 14/12/2026 · La Cosecha dentro de Tarjetas Tácticas
- Se quitó la pestaña «14 · Cosecha»; Incubación pasa a ser la 14. Un enlace viejo a `cosecha` abre «13 · Tarjetas Tácticas».
- El detalle de La Cosecha (`#ttwCosechaDetail`, con `#cosechaBody`) vive dentro del Tactical Weekly Report, justo después de «La Cosecha · últimas 3 semanas».
- Nuevo filtro «Tarjeta táctica» (`#ttwFilter`) junto a la semana: muestra todo, solo La Cosecha o un lanzamiento (filtra las secciones con `data-ttf`, las filas de la tabla 02 y la vista 05). No cambia lo guardado.

### Actualización 14/12/2026 · «13 · Tarjetas Tácticas» pasa a ser vista de resultados
- Se quitó todo el contenido de capacitación de la pestaña (guía por formato, «Cómo nace un nuevo lanzamiento», 01 Portafolio, 02 Desempeño, 03 Deep dive, 04 Decisión y 05 Vista por lanzamiento). La guía sigue en la presentación de cada tarjeta.
- La vista es solo el **Tactical Weekly Report**, con filtros de semana, tarjeta táctica, formato y kiosco (`tools/tarjetas/ttr.js`, `ttr.css`; se aplica con `python3 tools/tarjetas/apply.py`).
- Secciones: **Impacto de la semana** (por formato, con desglose por kiosco que se muestra u oculta) y, para La Cosecha, indicadores, **semana con semana** (mismo día vs. recuperados, cancelados y stock, con la marca del arranque del 9/12 en los 18 kioscos (`TTR_LAUNCH`; el lanzamiento oficial para toda la red va en `TTR_OFFICIAL` cuando se defina)), **¿cuánto tiempo tardamos en recuperarlo?** y la tabla **por kiosco**.
- Se eliminaron duplicados: la tabla vieja «La Cosecha · últimas 3 semanas» (COSECHA_3S, al 7 dic) queda reemplazada por la semanal de COSECHA_SNAP. La semanal y la curva son el total de las 18 tiendas; los filtros aplican al impacto, a los indicadores y a la tabla por kiosco.
- Si una tarjeta nueva tiene datos, se agrega a `TTR_CARDS` y su sección en `renderTTR`.

### Actualización 14/12/2026 · Embudo en «Impacto de la semana» y recuperación semanal de La Cosecha
- **Impacto de la semana** ahora sigue el embudo de las solicitudes creadas en la semana: Solicitudes → Aprobados (tasa de aprobación = aprobados ÷ solicitudes) → Desembolsados (conversión = desembolsados ÷ aprobados). Venta y lift siguen por fecha de desembolso.
- Datos del embudo: `tools/tarjetas/funnel/{tot,rej,dis}.tsv` (kiosco, semana MMDD, conteo), cargados por `apply.py` como `TTR_FUNNEL`. Se sacan de HubSpot con tres consultas `SELECT kiosco, DATE_TRUNC(createdate,'WEEK'), COUNT(*)` (pipeline 890269050, sin renovaciones, regla de kioscos): todas las solicitudes; solo Rechazado/Renovación enviada (1341410959, 1341410957); solo Desembolso/Pagado (1341580187, 1341580189). Semanas de lunes a domingo; se descartan filas de semanas fuera del rango.
- **La Cosecha · semana con semana** mide a cuántos recuperamos, sin montos: pendientes al inicio, nuevos aprobados sin desembolso el mismo día, recuperados, % recuperado = recuperados ÷ (pendientes al inicio + nuevos), cancelados y pendientes al cierre.

### Actualización 14/12/2026 · Evolución del embudo y orden en «Por kiosco»
- Nueva sección **¿Cómo evoluciona el embudo?** debajo de Impacto de la semana: tasa de aprobación y conversión por mes (desde junio) o por semana (desde el 5 oct), con la tabla de solicitudes, aprobados y desembolsados. Respeta los filtros de tarjeta, formato y kiosco. Datos por mes en `tools/tarjetas/funnel/month_{tot,rej,dis}.tsv` (mismas consultas que las semanales, con `DATE_TRUNC(createdate,'MONTH')`), cargados como `TTR_FUNNEL_M`.
- La tabla **Por kiosco** de La Cosecha se ordena tocando cualquier encabezado (otra vez para invertir).
- `apply.py` ahora también reemplaza el CSS de la vista (marcador `/*TTRCSS*/`).

### Actualización 14/12/2026 · Tarjeta «Bienvenida y Recomendado»
- Nueva tarjeta en el filtro del Tactical Weekly Report: arranque el 16/12/2026 en los mismos 18 kioscos, revisión final el 21/12/2026 (`TTR_LAUNCH`, `TTR_REVIEW`, `TTR_OFFICIAL`).
- Mide solicitudes por recomendación: fuente (`source`) «Recomendación (Alguien que conozco me recomendó)» o «Referencia Cliente». Datos por kiosco y semana en `tools/tarjetas/funnel/ref.tsv`, cargados como `TTR_REF` (consulta: `SELECT kiosco, DATE_TRUNC(createdate,'WEEK'), source, COUNT(*)` con `source LIKE '%ecomend%' OR source LIKE '%eferencia%'`).
- Secciones: indicadores antes/después del arranque, semana con semana y tabla por kiosco ordenable.

### Actualización 14/12/2026 · Recuperados por formato y kiosco; sin tasa de aprobación
- Impacto de la semana y la gráfica de evolución ya no muestran la tasa de aprobación: solo conversión (desembolsados ÷ aprobados).
- **La Cosecha · ¿a cuántos recuperamos?** es ahora una matriz: filas por formato que se despliegan en kioscos, columnas por semana (se desliza), celda = recuperados y % de los pendientes de la semana; última columna, pendientes hoy.
- Datos: `tools/cosecha/weekly/deals.tsv` (kiosco, fecha de creación, fecha de cierre, etapa, monto; sin datos de clientes) de los 18 kioscos desde el 1 nov. `build.py` genera `rec_weekly.json`, que `apply.py` carga como `TTR_RECW`.

### Actualización 14/12/2026 · La Cosecha más directa
- La sección queda en tres partes: (1) últimos 30 días: aprobados sin desembolso el mismo día, recuperados, pendientes y cancelados, por formato y kiosco (ordenable) con los recuperados por semana; (2) ¿cuánto tardan en regresar?: mediana y promedio en horas/días, distribución por días y "si no ha regresado después de 1/3/7/14 días, cuántos regresan".
- Se quitaron la matriz semanal, la curva acumulada y la tabla anterior por kiosco.
- Datos: `tools/cosecha/weekly/deals.json` ([kiosco, creación, cierre en minutos epoch, estado D/C/X/P], sin datos de clientes), cargado como `TTR_CSD`.
- **Colocación por semana** (en la tabla de La Cosecha): monto desembolsado cada semana por fecha de desembolso, en verde lo del mismo día y en amarillo lo recuperado otro día. `deals.json` ahora incluye el monto ([…, estado, monto]).

### Actualización 14/12/2026 · Bienvenida y Recomendado separadas
- Tres tarjetas en el filtro: **La Cosecha**, **Bienvenida** y **Recomendado** (arranque 16/12, revisión final 21/12). Configuración en `TTR_CFG`.
- **Bienvenida** (referidos al desembolsar): desembolsos con al menos un referido con «Autorización promoción referido» = sí, y número de referidos autorizados. Datos en `tools/tarjetas/funnel/bien.tsv` (kiosco, semana, desembolsos, con referidos, referidos), cargados como `TTR_BIEN`; consulta agrupada por `autorizacion_promocion_referido_1/2`.
- **Recomendado** (servicio postventa): solicitudes con fuente Recomendación o Referencia cliente (`TTR_REF`).
- La Cosecha: la tabla por formato y kiosco se cambió por **tarjetas por kiosco** (recuperados de cuántos, %, barra recuperados/pendientes/cancelados), agrupadas por formato y con selector «Ordenar».
- La Cosecha: selector **Últimos 30 días | Diciembre | Noviembre** (`TTR.csWin`). En cada tarjeta: «Puede recuperar» (pendientes, con monto), ⏰ vencen en ≤7 días (23 a 30 días desde la aprobación) y «con +30 días» (pendientes en HubSpot que ya pasaron el plazo).
- La Cosecha (versión actual): sin selector de periodo. Indicadores y tarjetas muestran **Nov y Dic** (aprobados no desembolsados el mismo día → recuperados, por mes de aprobación), **Puede recuperar** (pendientes desde el 1 nov, con ⏰ vencen en ≤7 días y «con +30 días»), cancelados y la **fecha de corte**.
- La Cosecha: en cada tarjeta, «Ver recuperados» despliega cada cliente recuperado (aprobación → desembolso, días, monto) con enlace al registro en HubSpot. **Sin nombres** (el sitio es público): el nombre solo se ve en HubSpot con acceso. Datos en `tools/cosecha/weekly/recovered.json` ([kiosco, id del deal, creación, desembolso, monto]), cargados como `TTR_RECL`.
- La Cosecha **alineada al filtro Semana**: indicadores, línea por formato y tarjetas muestran solo lo recuperado en la semana elegida (por fecha de desembolso), con la lista de cada recuperado (aprobación → desembolso, días, monto, enlace a HubSpot, sin nombres). «Pendientes» = venían sin desembolsar + nuevos de la semana. «Puede recuperar» es siempre al corte. La barra de la semana elegida se resalta en Colocación por semana.
- 16/12/2026 15:40 · La Cosecha actualizada al 16 dic (941 aprobados de los 18 kioscos). Nuevo: si un cliente con un aprobado pendiente se cancela y vuelve a solicitar (re-solicitud, mismo nombre, ≤45 días), se cuenta como recuperado desde la primera aprobación y el crédito cancelado deja de contar como cancelado.
