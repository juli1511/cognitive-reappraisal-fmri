# Plan de análisis (fijado antes de analizar)

Fecha: 2026-12-12
Proyecto: Reaccionar y cuestionar, reevaluación cognitiva con fMRI (ds000108)

## Hipótesis

Al reinterpretar una imagen negativa aumentará la actividad de la corteza prefrontal (control ejecutivo). La amígdala quedará igual, porque una emoción se reemplaza por otra. La persona se sentirá menos mal (esta parte no se puede probar sin los puntajes).

## Datos verificados

- 34 participantes, 200 sesiones con imagen y tabla de eventos.
- Las personas 24, 28, 29 y 34 tienen 5 sesiones; las otras 30 tienen 6.
- 799 imágenes (`_Stim`) por condición en esas 200 sesiones.

## Condiciones (nombres reales en los archivos)

| Nombre en el archivo | Qué significa |
| --- | --- |
| Look_Neutral_Stim | Mirar una imagen neutra |
| Look_Neg_Stim | Mirar una imagen negativa |
| Reapp_Neg_Stim | Reinterpretar una imagen negativa |

Los sufijos indican la etapa del ensayo: `_Cue` (instrucción, 2 s), `_Stim` (imagen, 8 s), `_Ant` (espera de 4 s) y `_Rating` (pantalla de puntaje).

## Decisiones

| Decisión | Propuesta |
| --- | --- |
| Comparación principal | Reapp_Neg_Stim menos Look_Neg_Stim |
| Zona prefrontal | Giro frontal inferior de ambos lados (ventrolateral) |
| Segunda zona | Amígdala de ambos lados |
| Definición de las zonas | Atlas Harvard-Oxford, elegido sin mirar resultados |
| Excluir una sesión | Movimiento medio de la cabeza mayor a 0,5 mm |
| Excluir una persona | Menos de 4 sesiones utilizables |
| Dos pruebas principales | Umbral de 0,025 para cada una |
| "La amígdala queda igual" | Prueba de equivalencia con un margen de d = 0,5 |

## Control de calidad previo

Antes de mirar la comparación principal: Look_Neg_Stim contra Look_Neutral_Stim en el grupo. Se espera más actividad en zonas visuales y posiblemente en la amígdala.

## Exploratorio

El mapa de cerebro completo (FDR, q < 0,05) y todo lo que aparezca fuera de las dos zonas se informa como exploratorio.
