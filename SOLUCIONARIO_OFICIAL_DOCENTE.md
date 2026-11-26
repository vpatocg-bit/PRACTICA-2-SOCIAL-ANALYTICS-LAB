# ESCUELA SUPERIOR POLITÉCNICA DE CHIMBORAZO (ESPOCH)
## FACULTAD DE ADMINISTRACIÓN DE EMPRESAS · CARRERA DE MARKETING
### MÓDULO: ANALÍTICA WEB, SEO Y SEM / GESTIÓN ANALÍTICA DE ACTIVOS DIGITALES (GAAD)
**OCTAVO SEMESTRE · CÁTEDRA DE ANALÍTICA DIGITAL AVANZADA**

---

# GUÍA PEDAGÓGICA Y SOLUCIONARIO TÉCNICO OFICIAL PARA EL DOCENTE
## PRÁCTICA 2: SOCIAL ANALYTICS LAB (v4.0)
**Caso Empresarial:** Dulces Andinos Riobamba  
**Período de Análisis:** 30 Días Continuos (Facebook, Instagram y TikTok)  
**Acceso Exclusivo:** Panel Docente (PIN de Seguridad: `1628`)  
**Escala Oficial:** 0.0 a 10.0 Puntos  

---

> ### 🔒 DOCUMENTO CONFIDENCIAL DE EVALUACIÓN DOCENTE
> Este documento contiene la pauta oficial de corrección, las respuestas modelo exigidas al estudiante campo por campo, y el **fundamento analítico riguroso ("¿Por qué debe contestar eso?")** para que el docente pueda evaluar objetivamente las evidencias, justificaciones y decisiones presentadas por cada alumno o grupo.

---

## 📋 MATRIZ DE CRITERIOS Y PONDERACIÓN OFICIAL (10.0 PUNTOS)

| Criterio | Nombre en Rúbrica | Ponderación | Evidencia Exigida |
| :---: | :--- | :---: | :--- |
| **C1** | **Exploración y Depuración de Datos** | **1.5 pts** | Navegación analítica, filtrado por red/variable, ordenamiento y detección de inconsistencias. |
| **C2** | **Justificación Técnica de Auditoría** | **1.0 pt** | Corrección matemática fundamentada distinguiendo errores genuinos de picos comerciales legítimos. |
| **C3** | **Delimitación y Selección de KPI** | **1.0 pt** | Formulación coherente del problema, pregunta investigable, hipótesis contrastable y datos necesarios. |
| **C4** | **Cálculo de Indicadores** | **2.0 pts** | Construcción de al menos 3 métricas con variables, operadores, unidad y cálculo numérico exacto. |
| **C5** | **Interpretación y Comparaciones** | **2.0 pts** | Respuesta a las 5 preguntas cualitativas por KPI y resolución de las 2 comparaciones obligatorias. |
| **C6** | **Benchmarking Competitivo Ético** | **1.0 pt** | Comparación de métricas públicas homogéneas, cuotas de interacción y respeto a datos privados. |
| **C7** | **Decisiones Estratégicas y Presupuesto** | **1.0 pt** | 3 decisiones estructuradas en 7 partes (A-G) y optimización de 100 créditos presupuestarios. |
| **C8** | **Línea Base y Transferencia GAAD** | **0.5 pt** | Cuadro consolidado de 30 días, 3 recomendaciones y metodología de réplica en empresa real. |
| **TOTAL** | **CALIFICACIÓN ACADÉMICA OFICIAL** | **10.0 pts** | **Nota definitiva validada por cátedra.** |

---

# RESOLUCIÓN DETALLADA POR ETAPAS: ¿QUÉ DEBE CONTESTAR Y POR QUÉ?

---

## ETAPA 1: EMPRESA Y OBJETIVOS (DELIMITACIÓN DEL PROBLEMA)

### 1.1 Diagnóstico de la Situación Comercial
* **¿Qué debe contestar el estudiante?:**
  > *«Dulces Andinos Riobamba presenta una desconexión crítica en su embudo digital: acumula más de 95.000 impresiones totales en los últimos 30 días a través de Facebook, Instagram y TikTok, pero únicamente logró concretar 53 pedidos comerciales cerrados mediante WhatsApp Business. La empresa genera atención y visualizaciones en redes sociales pero no logra convertirlas de manera proporcional en ventas tangibles, dependiendo de tráfico disperso que no se traduce en ingresos para sus productos tradicionales.»*
* **¿Por qué debe contestar eso?:**
  > *Porque un analista de marketing de octavo semestre debe demostrar pensamiento crítico para identificar la contradicción entre "métricas de vanidad" (impresiones brutas) y "métricas de negocio" (pedidos pagados). El estudiante que únicamente mencione que la empresa vende dulces sin citar la brecha cuantitativa de 95.000 vs 53 demuestra un nivel puramente descriptivo y no analítico.*

### 1.2 Identificación del Público Objetivo y Buyer Personas
* **¿Qué debe contestar el estudiante?:**
  > Debe identificar la coexistencia de 2 segmentos claramente diferenciados:
  > 1. **Turistas gastronómicos (Segmento Valeria Gómez - 29 años):** Consumen Instagram y TikTok; compran cajas de regalo "Sabores del Chimborazo" y mermeladas andinas como recuerdo de viaje. Su motivación es la experiencia, la autenticidad y el empaque estético.
  > 2. **Consumidores tradicionales locales (Segmento Don Carlos Moreno - 54 años / Esteban Andrade - 34 años):** Consumen Facebook y WhatsApp; compran dulce de higo con queso para consumo familiar de fin de semana o cajas institucionales corporativas. Su motivación es la confianza, el sabor tradicional riobambeño y la rapidez de despacho.
* **¿Por qué debe contestar eso?:**
  > *Porque las métricas de redes sociales cambian radicalmente según el buyer persona: Instagram atrae al turista con alto engagement visual y guardados de recetas, mientras Facebook fideliza al cliente local de compra recurrente. No se puede plantear una estrategia digital unificada sin segmentación.*

---

### 1.3 Solucionario según el Objetivo Empresarial Seleccionado (6 Opciones)
El estudiante debe seleccionar **1 objetivo** y desarrollar su delimitación. A continuación se detalla la respuesta correcta para cada uno:

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 1: INCREMENTAR EL RECONOCIMIENTO DE MARCA                                                │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Qué canal social genera el mayor volumen de alcance de cuentas únicas con una      │
│     frecuencia de exposición equilibrada (1.8 a 2.5 veces) sin saturar a la audiencia de Riobamba?│
│   - Hipótesis: TikTok genera el 42.3% de las impresiones brutas, pero su audiencia está geográ-   │
│     ficamente dispersa a nivel nacional, mientras Facebook concentra el 68% del alcance único     │
│     efectivo en la ciudad de Riobamba y la provincia de Chimborazo.                               │
│   - Variables: Alcance único (reach), Impresiones totales, Frecuencia promedio (ERP).             │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque el reconocimiento de marca no se mide solo con impresiones repetidas (que pueden ser del │
│   mismo usuario), sino con alcance único deduplicado y frecuencia controlada. Una frecuencia      │
│   mayor a 5.0 satura al público, mientras que un alcance fuera de la zona comercial es inútil.   │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 2: MEJORAR EL ENGAGEMENT DE LOS CONTENIDOS                                               │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Qué formatos y temáticas obtienen la mayor tasa de interacción relativa (ERR) y    │
│     qué proporción corresponde a interacciones de alto valor como guardados y compartidos?        │
│   - Hipótesis: Los carruseles gastronómicos y los videos de preparación en pailas de cobre        │
│     alcanzan un ERR superior al 6.5%, superando en más de 3 puntos porcentuales a las fotografías │
│     estáticas de producto con precio directo.                                                     │
│   - Variables: Me gusta, Comentarios, Compartidos, Guardados, Alcance de la publicación.          │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque el engagement moderno (ERR) pondera las interacciones activas. En Instagram y TikTok,    │
│   los guardados indican intención de compra diferida o valor de referencia, a diferencia de los   │
│   "likes" rápidos que no generan compromiso de marca.                                             │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 3: AUMENTAR EL CRECIMIENTO DE SEGUIDORES                                                 │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Cuál es la velocidad de crecimiento neto de comunidad en cada canal y qué red      │
│     social presenta la menor tasa de deserción (churn rate)?                                      │
│   - Hipótesis: TikTok presenta la mayor tasa de crecimiento porcentual neto (+14.0%, +210 seg),   │
│     pero su tasa de deserción es un 40% más volátil frente a la comunidad madura y consolidada   │
│     de Facebook (+2.0% neto con alta lealtad).                                                    │
│   - Variables: Seguidores iniciales, Nuevos seguidores, Seguidores perdidos (bajas), Finales.     │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque evaluar solo "nuevos seguidores" oculta la fuga de audiencia. El crecimiento real es el  │
│   balance neto (Nuevos - Bajas) dividido entre la base inicial.                                   │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 4: GENERAR TRÁFICO HACIA EL CATÁLOGO DIGITAL                                             │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Qué red social canaliza el mayor porcentaje de clics salientes (CTR) hacia el      │
│     catálogo digital en relación a sus impresiones y visitas al perfil?                           │
│   - Hipótesis: Instagram genera el CTR más elevado hacia el enlace de biografía (2.45%), superan- │
│     do con amplitud a TikTok cuyo CTR no supera el 0.65% debido a la baja propensión de salida.   │
│   - Variables: Clics en enlace de biografía, Visitas al perfil, Impresiones totales, Alcance.     │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque las redes sociales son jardines cerrados que penalizan que el usuario salga. Medir el    │
│   CTR del enlace de biografía demuestra si el Call to Action (CTA) del contenido fue persuasivo.  │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 5: INCREMENTAR CONSULTAS COMERCIALES Y VENTAS (WHATSAPP)                                 │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Qué plataforma genera la mayor tasa de conversión de clics a consultas efectivas   │
│     de WhatsApp y cuál tiene la mejor tasa de cierre de pedidos monetizados?                      │
│   - Hipótesis: Facebook e Instagram concentran el 86.8% de los pedidos cerrados (46 de 53), mien- │
│     tras TikTok genera menos del 13.2% de las ventas a pesar de acumular el 42% de impresiones.   │
│   - Variables: Clics a WhatsApp, Consultas comerciales recibidas, Pedidos cerrados atribuibles.   │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque este objetivo ataca directamente el cuello de botella del negocio. Un canal con muchas   │
│   consultas pero pocas ventas indica problemas en el proceso de atención y cierre en WhatsApp.    │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ OBJETIVO 6: MEJORAR EL RENDIMIENTO DE VIDEOS Y FORMATOS DINÁMICOS                                 │
├───────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • ¿QUÉ DEBE CONTESTAR?                                                                            │
│   - Pregunta: ¿Cómo influye la duración del video y el gancho visual en los primeros 3 segundos   │
│     sobre la tasa de finalización (VCR) de Reels y TikToks?                                       │
│   - Hipótesis: Los videos de menos de 22 segundos con gancho de degustación sensorial en los pri- │
│     meros 3 segundos superan el 40% de retención completa frente al 18% de videos promocionales.  │
│   - Variables: Reproducciones de video, Visualizaciones al 100%, Impresiones, VCR.               │
│ • ¿POR QUÉ DEBE CONTESTAR ESO?                                                                    │
│   Porque los algoritmos de video vertical (Meta y TikTok) premian el Video Completion Rate (VCR)  │
│   para viralizar contenidos. Si el video es abandonado al segundo 3, el alcance se detiene.       │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## ETAPA 2: EXPLORACIÓN Y AUDITORÍA DE DATOS

En esta etapa, el estudiante debe auditar la base de 90 registros sin que el sistema le revele dónde están los errores.

### 2.1 Las 6 Anomalías Reales y Procedimiento de Corrección

#### 1. Registro `FB_D07` (Facebook - Día 7): Error Aritmético Totalizador
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `interacciones`
  * *Valor observado:* `310`
  * *Valor corregido:* `120`
  * *Procedimiento:* Sumar los componentes individuales: Me gusta (65) + Comentarios (18) + Compartidos (22) + Guardados (15) = 120.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* La variable `interacciones` es un campo totalizador sintético. Si no coincide con la suma de sus componentes, se produce una violación de consistencia interna aritmética que inflaría artificialmente el cálculo del ERR en Facebook.

#### 2. Registro `IG_D12` (Instagram - Día 12): Error de Convención de Signo
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `seguidores_perdidos`
  * *Valor observado:* `-8`
  * *Valor corregido:* `8`
  * *Procedimiento:* Convertir a magnitud escalar positiva $\| -8 \| = 8$.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* La base de datos calcula los seguidores finales como: $\text{Final} = \text{Inicial} + \text{Nuevos} - \text{Perdidos}$. Si el estudiante mantiene `-8`, la ecuación resta un negativo ($18 - (-8) = +26$), sumando 8 seguidores adicionales ficticios a la comunidad.

#### 3. Registro `TT_D19` (TikTok - Día 19): Error Tipográfico / Cero Adicional
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `impresiones`
  * *Valor observado:* `185.000`
  * *Valor corregido:* `18.500`
  * *Procedimiento:* Conciliar la serie de frecuencia: $18.500 / 1.850 = 10.0$ veces (frecuencia consistente con un video viral).
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Con 185.000 impresiones sobre 1.850 personas alcanzadas, la frecuencia daría 100 veces por persona en 24 horas, lo cual es humanamente y algorítmicamente imposible en tráfico orgánico. Hubo un error de digitación de un cero espurio.

#### 4. Registro `FB_D24` (Facebook - Día 24): Inconsistencia de Embudo
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `clics_enlace`
  * *Valor observado:* `420`
  * *Valor corregido:* `42`
  * *Procedimiento:* Deduplicación por factor de sesión de servidor para normalizar el CTR al 20% sobre el alcance de 210 cuentas.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Es imposible que 210 personas alcanzadas generen 420 clics únicos hacia el catálogo (CTR del 200%). El servidor de analítica registró múltiples eventos repetidos por reintentos de conexión.

#### 5. Registro `IG_D21` (Instagram - Día 21): Dato Faltante (Missing Value)
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `guardados`
  * *Valor observado:* `0 / null`
  * *Valor corregido:* `28`
  * *Procedimiento:* Imputación estadística basada en la media de guardados de posts similares (carruseles gastronómicos de recetas tradicionales).
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* El post tiene 45 comentarios y 80 compartidos; registrar 0 guardados evidencia una pérdida de señal en la API de Meta Graph. En analítica digital avanzada, los datos faltantes no se dejan en cero si distorsionan la serie, sino que se imputan con la media del formato equivalente.

#### 6. Registro `TT_D28` (TikTok - Día 28): Ruptura de Saldo Temporal
* **¿Qué debe contestar el estudiante?:**
  * *Variable afectada:* `seguidores_finales`
  * *Valor observado:* `1.580`
  * *Valor corregido:* `1.632`
  * *Procedimiento:* Conciliación contable de serie de tiempo: $1.620 \text{ iniciales} + 15 \text{ nuevos} - 3 \text{ perdidos} = 1.632$.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Los seguidores son una variable de inventario acumulado continuo. El registro mostraba 1.580, lo que representaría una pérdida mágica de 52 seguidores sin justificación en el campo de bajas.

---

### 2.2 Los 2 Outliers Legítimos (¡PROHIBIDO MODIFICAR!)
* **Caso 1: `IG_D15` (Instagram Día 15 - 4.800 impresiones / 320 comentarios):**
  * *¿Qué debe contestar?:* Mantener el dato original sin modificarlo.
  * *¿Por qué?:* Corresponde al sorteo de las Fiestas de Riobamba en alianza con una micro-influencer local. Es un evento de marketing legítimo. Si un estudiante lo borra o reduce, comete el error de amputar la realidad comercial del negocio.
* **Caso 2: `FB_D10` (Facebook Día 10 - 12 consultas WhatsApp):**
  * *¿Qué debe contestar?:* Mantener el dato original.
  * *¿Por qué?:* Se debió a la publicación de la caja regalo corporativa para instituciones de Chimborazo.

---

## ETAPA 3: LABORATORIO DE MÉTRICAS Y 2 COMPARACIONES OBLIGATORIAS

### 3.1 Constructor de Indicadores Personalizados (Al menos 3 Cálculos)

#### Indicador 1: Tasa de Engagement por Alcance (ERR)
* **¿Qué debe contestar?:**
  * *Numerador:* `interacciones` (Me gusta + Comentarios + Compartidos + Guardados)
  * *Denominador:* `alcance`
  * *Estructura de Fórmula:* `(Numerador / Denominador) * 100`
  * *Resultados Numéricos (Modo Grupal 30 Días):*
    * **Facebook:** $(1.150 / 18.500) \times 100 =$ **`6.22%`**
    * **Instagram:** $(1.280 / 14.200) \times 100 =$ **`9.01%`** *(Líder absoluto de engagement)*
    * **TikTok:** $(1.450 / 32.000) \times 100 =$ **`4.53%`**
  * *Unidad:* `%` (Porcentaje)
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* El ERR es el estándar de oro en analítica de redes sociales porque relativiza la interacción frente a las personas que realmente vieron el post, eliminando la distorsión del número de seguidores inertes que no ven el contenido debido al algoritmo orgánico.

#### Indicador 2: CTR hacia el Catálogo Digital (Click-Through Rate)
* **¿Qué debe contestar?:**
  * *Numerador:* `clics_enlace`
  * *Denominador:* `impresiones` o `visitas_perfil`
  * *Resultados Numéricos:*
    * **Instagram:** $(700 / 28.600) \times 100 =$ **`2.45%`**
    * **TikTok:** $(290 / 44.800) \times 100 =$ **`0.65%`**
  * *Unidad:* `%` (Porcentaje)
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Mide la capacidad de movilización de la audiencia fuera de la red social. Instagram tiene un CTR casi 4 veces mayor que TikTok hacia el catálogo de dulces.

#### Indicador 3: Tasa de Cierre Comercial en WhatsApp Business
* **¿Qué debe contestar?:**
  * *Numerador:* `pedidos_cerrados`
  * *Denominador:* `consultas_comerciales`
  * *Resultado Global:* $(53 \text{ pedidos} / 152 \text{ consultas}) \times 100 =$ **`34.87%`**
  * *Por Plataforma:* Facebook: $38.89\%$ (28/72) | Instagram: $31.03\%$ (18/58) | TikTok: $31.82\%$ (7/22).
  * *Unidad:* `%` (Porcentaje)
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Conecta la analítica de redes con los ingresos de la empresa. Indica que el 65.13% de los prospectos que escriben a WhatsApp abandonan la compra sin cerrar, evidenciando un problema en la atención al cliente o lentitud de respuesta.

---

### 3.2 Las Dos Comparaciones Fundamentadas de Rendimiento

#### Comparación 1: Plataforma A vs Plataforma B (Tasa de Interacción / ERR)
* **¿Qué debe contestar el estudiante? (Texto modelo):**
  > *«Al contrastar el engagement relativo, Instagram alcanza un ERR medio del 9.01% frente al 6.22% de Facebook y el 4.53% de TikTok. Esta diferencia no es casual: responde a la tipología de contenido. En Instagram, el 40% de las publicaciones correspondieron a carruseles gastronómicos con recetas de dulce de higo y maridaje con queso de hoja, los cuales registraron 320 guardados de turistas. En cambio, Facebook utilizó principalmente imágenes estáticas con bajo ratio de compartidos. En conclusión, Instagram consolida un vínculo cualitativo superior por persona alcanzada.»*
* **¿Por qué debe contestar eso?:**
  > *Porque no basta con decir "Instagram tiene más engagement". El estudiante debe justificar la causa causal en los formatos (carruseles vs imágenes estáticas) y en el tipo de interacción (guardados de turistas vs likes efímeros).*

#### Comparación 2: Visibilidad (Impresiones) vs Conversión Comercial (WhatsApp / Pedidos)
* **¿Qué debe contestar el estudiante? (Texto modelo):**
  > *«Se evidencia una severa contradicción estratégica entre la visibilidad y el rendimiento monetario: TikTok concentra el 42.3% de las impresiones totales de la empresa (44.800) pero únicamente aporta el 13.2% de los pedidos cerrados (7 de 53). Por el contrario, Facebook acumula el 30.6% de impresiones (32.400) pero genera el 52.8% de los pedidos cerrados (28 ventas). Esta discrepancia ocurre porque el algoritmo de TikTok distribuyó los videos masivamente a nivel nacional fuera de Riobamba hacia usuarios que no pueden retirar en tienda física ni pagar altos costos de envío para productos perecibles. Facebook e Instagram, al estar anclados en audiencias locales y turistas presentes en la ciudad, generan conversiones reales inmediatas.»*
* **¿Por qué debe contestar eso?:**
  > *Porque este es el aprendizaje nuclear de la práctica: **las impresiones masivas no pagan nóminas ni compran materia prima**. El estudiante debe comprender que la viralidad deslocalizada es una métrica de vanidad si la logística de la empresa no puede abastecer al público alcanzado.*

---

## ETAPA 4: BENCHMARKING COMPETITIVO (MÉTRICAS PÚBLICAS)

### 4.1 Matriz Homogénea de Competidores
* **¿Qué debe contestar?:**

| Empresa | Seguidores | Posts | Interacciones Públicas | Interacción / Post | Cuota de Interacción (Share of Engagement) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Dulces Andinos Riobamba** (Empresa) | **9.400** | **42** | **3.880** | **92.4** | **24.05%** |
| **Dulces de la Sierra** (Líder Tradicional) | 18.500 | 65 | 5.200 | 80.0 | **32.24%** |
| **Tradición Andina** (Directo Artesanal) | 8.200 | 32 | 2.950 | 92.2 | **18.29%** |
| **Sabores del Chimborazo** (Challenger Video) | 11.400 | 28 | 4.100 | 146.4 | **25.42%** |
| **TOTAL MERCADO MUESTRA** | **47.500** | **167** | **16.130** | **96.6** | **100.00%** |

* **¿Por qué debe contestar eso?:**
  1. **Eficiencia por Post:** Dulces Andinos (92.4) supera al líder *Dulces de la Sierra* (80.0), lo que demuestra que publicar más no siempre es mejor si el contenido pierde relevancia.
  2. **Amenaza Competitiva:** *Sabores del Chimborazo* lidera en impacto por post (146.4) porque publica videos dinámicos de preparación artesanal, formato que Dulces Andinos debe replicar.
  3. **Principio de Benchmarking Ético:** Solo se pueden comparar métricas públicas observables. **Penalización con 0 puntos** al alumno que invente ventas o clics privados de los competidores.

---

## ETAPA 5: DECISIONES ESTRATÉGICAS Y PRESUPUESTO (100 CRÉDITOS)

### 5.1 Las 3 Decisiones con Estructura de 7 Componentes (A-G)

#### Decisión 1: Automatización y Optimización del Cierre en WhatsApp Business
* **A. Problema identificado:** 152 consultas recibidas pero solo 53 pedidos cerrados (tasa de abandono en chat del 65.13%).
* **B. Evidencia numérica:** Tasa de cierre actual: $34.87\%$. Tiempo medio de respuesta superior a 2.5 horas.
* **C. Interpretación analítica:** Los turistas y clientes en tránsito demandan inmediatez; la demora en enviar precios enfría la compra.
* **D. Alternativas:** 1) Contratar un vendedor adicional a tiempo completo; 2) Configurar respuestas predeterminadas automáticas y catálogo móvil directo en WhatsApp Business.
* **E. Decisión fundamentada:** Implementar automatización con catálogo digital interactivo y respuestas rápidas para cotizaciones de cajas de dulces.
* **F. Meta SMART:** Elevar la tasa de cierre del $34.87\%$ al $48.0\%$ en los próximos 60 días (alcanzando 75+ pedidos cerrados).
* **G. Indicador de seguimiento:** Tasa de Cierre de WhatsApp $\left(\frac{\text{Pedidos}}{\text{Consultas}}\right) \times 100$.
* *¿Por qué debe contestar eso?:* Porque es la acción con el ROI más rápido: convierte el tráfico que ya está llegando sin gastar en nueva pauta.

#### Decisión 2: Reorientación del Formato Audiovisual en TikTok y Reels
* **A. Problema identificado:** Videos largos con abandono temprano y bajo ratio de conversión a pedidos (7 pedidos de 44.800 impresiones).
* **B. Evidencia numérica:** VCR (tasa de finalización) de apenas $24.5\%$ y tasa de gancho de 3 segundos del $31.0\%$.
* **C. Interpretación analítica:** Los videos carecen de un gancho sensorial al inicio y no incluyen llamada a la acción (CTA) orientada a envíos nacionales.
* **D. Alternativas:** 1) Abandonar TikTok; 2) Producir cápsulas de menos de 22 segundos mostrando la elaboración en pailas de cobre con CTA a envíos a domicilio.
* **E. Decisión fundamentada:** Adoptar el modelo de micro-video sensorial con gancho en los primeros 3 segundos promoviendo despachos nacionales.
* **F. Meta SMART:** Subir el VCR al $38.0\%$ y triplicar los pedidos atribuibles a TikTok de 7 a 20 al mes.
* **G. Indicador de seguimiento:** Video Completion Rate (VCR) y Pedidos Atribuibles de TikTok.
* *¿Por qué debe contestar eso?:* Porque resuelve la brecha frente a *Sabores del Chimborazo* en el formato que domina el algoritmo actual.

#### Decisión 3: Activación de Micro-pauta Hiperlocalizada en Riobamba
* **A. Problema identificado:** El alcance orgánico de Facebook está estancado en un crecimiento del 2.0% neto mensual.
* **B. Evidencia numérica:** Facebook aporta el 52.8% de las ventas actuales (28 pedidos), demostrando alta efectividad de conversión pero bajo volumen nuevo.
* **C. Interpretación analítica:** Existe demanda turística en hoteles y terminales que el algoritmo orgánico no alcanza.
* **D. Alternativas:** 1) Volantes impresos en terminales; 2) Micro-pauta en Meta Ads con radio geográfico estricto de 5 km alrededor del centro histórico y hoteles.
* **E. Decisión fundamentada:** Invertir en anuncios patrocinados de fin de semana dirigidos a personas en tránsito por Riobamba ofreciendo entrega directa en hotel.
* **F. Meta SMART:** Generar 40 nuevas consultas comerciales por fin de semana y captar al menos 25 pedidos cerrados adicionales al mes.
* **G. Indicador de seguimiento:** Consultas comerciales de pauta y Pedidos Atribuibles locales.
* *¿Por qué debe contestar eso?:* Porque combina el canal de mayor tasa de cierre (Facebook/WhatsApp) con segmentación geográfica precisa.

---

### 5.2 Desglose Óptimo del Presupuesto (100 Créditos Exactos)

| Acción Seleccionada | Costo | Justificación Técnica de Negocio |
| :--- | :---: | :--- |
| **`act_4` Micro-pauta hiperlocalizada en Riobamba (radio 5km)** | **35 cr** | Ataca directamente al target turístico con alta propensión de compra en hoteles y terminales de Riobamba. |
| **`act_1` Producción audiovisual en pailas de cobre (Reels/TikTok)** | **30 cr** | Corrige la retención de video, elevando el VCR del 24% al 38% y compitiendo con el líder en video. |
| **`act_3` Automatización de WhatsApp Business y catálogo directo** | **25 cr** | Elimina la lentitud de respuesta en chat, elevando la tasa de cierre del 34.8% al 48%. |
| **`act_7` Protocolo de atención y retención post-venta turística** | **10 cr** | Fideliza al turista para envíos nacionales una vez que regresa a su ciudad de origen (Quito/Guayaquil). |
| **TOTAL GASTADO** | **100 / 100 cr** | **Equilibrio óptimo entre captación de tráfico nuevo y monetización del embudo.** |

---

## ETAPA 6: LÍNEA BASE E INFORME FINAL (TRANSFERENCIA AL PROYECTO GAAD)

### 6.1 Cuadro Consolidado de la Línea Base de 30 Días
* **¿Qué debe contestar el estudiante?:**
  * *Impresiones Totales Depuradas:* **105.800** (FB: 32.400 | IG: 28.600 | TT: 44.800).
  * *Cuentas Únicas Alcanzadas:* **64.700** (FB: 18.500 | IG: 14.200 | TT: 32.000).
  * *Frecuencia Media de Exposición (ERP):* **1.63 veces**.
  * *Interacciones Totales Activas:* **3.880** | *Guardados:* **535**.
  * *Seguidores Finales:* **9.886** (+486 seguidores netos, +5.17% mensual).
  * *Clics al Catálogo / Biografía:* **1.340 clics** (CTR Global: 1.27%).
  * *Consultas WhatsApp Recibidas:* **152 consultas**.
  * *Pedidos Comerciales Cerrados:* **53 pedidos** (*Tasa Global de Cierre:* **34.87%**).
  * *Ticket Promedio por Pedido:* **$18.50** | *Ingresos Atribuibles a Redes:* **$980.50**.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* La línea base representa el punto de partida cero (Mes 1). Sin estas métricas consolidadas, es imposible demostrarle a la gerencia si las futuras campañas del semestre tuvieron éxito o fracasaron.

### 6.2 Las 3 Recomendaciones Gerenciales Priorizadas
* **¿Qué debe contestar?:**
  1. **Prioridad 1 (Corto Plazo - 15 días):** Implementar de inmediato la automatización de WhatsApp Business y catálogo directo para recuperar al 65% de usuarios que hoy abandonan la consulta sin comprar.
  2. **Prioridad 2 (Mediano Plazo - 30 días):** Activar micro-pauta en Meta Ads con $35 de presupuesto los fines de semana en hoteles de Riobamba con entrega a domicilio.
  3. **Prioridad 3 (Largo Plazo - 60 días):** Sustituir en TikTok los videos largos por micro-cápsulas de 15 a 22 segundos de preparación tradicional en pailas de cobre con CTA a envíos nacionales.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Sigue el principio gerencial de optimización de embudos: primero se corrige la fuga de ventas que ya llegan (WhatsApp), luego se potencia la pauta local y finalmente se trabaja la marca a largo plazo.

### 6.3 Metodología de Transferencia al Proyecto GAAD (Empresa Real)
* **¿Qué debe contestar?:**
  1. **Conexión de Métricas Nativas:** Conectar Meta Business Suite y TikTok Analytics de la empresa real asignada para recopilar 30 días de registros reales.
  2. **Auditoría de Inconsistencias:** Depurar clics duplicados y conciliar saldos de seguidores antes de hacer cálculos.
  3. **Fijación de Línea Base Inicial (Mes 0):** Calcular el ERR, CTR y tasa de cierre actual de la empresa real.
  4. **Trazabilidad por Enlaces UTM:** Implementar enlaces diferenciados por red social hacia WhatsApp para medir con exactitud de dónde provienen las ventas reales.
  5. **Medición de Impacto y ROI:** Contrastar el incremento en pedidos cerrados al cabo de 30 días de ejecutar el plan de acción presupuestario.
* **¿Por qué debe contestar eso?:**
  * *Fundamento:* Demuestra que el simulador no fue un ejercicio aislado, sino el entrenamiento técnico necesario para auditar con éxito una empresa real en el proyecto de fin de semestre de la carrera de Marketing.

---

**FIN DE LA GUÍA PEDAGÓGICA Y SOLUCIONARIO TÉCNICO OFICIAL · v4.0**  
*Cátedra de Analítica Web, SEO y SEM · Octavo Semestre de Marketing · ESPOCH*
