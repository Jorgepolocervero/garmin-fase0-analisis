# Análisis de mi Fase 0 con Python

Estoy en un máster de IA y Big Data y vengo del deporte: soy entrenador
(TAFAD) y corredor de ultratrail. Este repo es mi primer proyecto de datos
con Python, hecho con mis propios datos de entrenamiento.

## El problema
En diciembre de 2026 arranqué mi Fase 0 (vuelta progresiva al entrenamiento,
con trabajo sin impacto y bici como base). Quería ver qué decían mis datos
de ese arranque: cuánto volumen llevaba, qué tipos de sesión hacía y cómo
dormía. Y, sobre todo, qué NO podían decir todavía.

## Los datos
- Sesiones sincronizadas desde mi Garmin/Health Connect.
- - El repo incluye solo un ejemplo mínimo de partida
  -   (`datos/sesiones_ejemplo.csv`): mis dos primeras sesiones registradas,
  -     tal como quedaron en mi ejercicio del máster. Mi historial completo no
  -   se sube.
  -   - Del sueño, de momento solo tengo el agregado de ese ejercicio: 6 noches
      -   con una media cercana a 8,8 h en cama. El detalle noche a noche está
      -     pendiente de exportar.
   
      - ## Qué hace el código
      - - `analisis_sesiones.py` — lee el CSV de sesiones y calcula minutos
        -   totales, duración media y sesiones por tipo, con bucles y el módulo
        -     `csv` (sin pandas, de momento). Si una sesión no trae zona, la deja
        -   como dato que falta en vez de inventarla.
        -   - `analisis_sueno.py` — preparado para el CSV de sueño noche a noche:
            -   total, media y las noches más corta y más larga, para ver lo que una
            -     media esconde.
         
            - Con el ejemplo de partida, la salida es: 2 sesiones, 74 minutos en total
            - y 37 minutos de media. Son los mismos números de comprobación de mi
            - ejercicio del máster.
         
            - ## Qué aprendí
         
            - - A representar datos reales como listas de diccionarios y a recorrerlos
              -   con bucles antes de usar librerías.
              -   - Que una media sola engaña: en sueño y en volumen semanal, una sola
                  -   sesión larga (o una noche muy mala) mueve el número entero.
                  -   - Que un porcentaje de crecimiento sobre una semana de dos sesiones no
                      -   dice gran cosa, aunque el cálculo sea correcto.
                   
                      -   ## Limitaciones (lo que estos datos no pueden decir)
                   
                      -   - Entreno sin banda de pecho: mis sesiones no traen pulso, así que no hay
                          -   tiempo real por zonas ni se puede concluir nada sobre intensidad real.
                          -   - Tiempo en cama no es tiempo dormido: la media de sueño es solo una
                              -   aproximación.
                              -   - Con dos sesiones no hay tendencia que valga. Esto es una foto del
                                  -   arranque, no una conclusión.
                               
                                  -   ## Siguientes pasos
                               
                                  -   - Exportar mi historial completo a `datos/sesiones.csv` (el script ya lo
                                      -   busca primero) y el sueño noche a noche a `datos/sueno.csv`.
                                      -   - Repetir el análisis por semanas y añadir un gráfico sencillo de volumen.
                                          - - Cuando lo aprenda en el máster, rehacer el análisis con pandas y
                                            -   comparar los dos enfoques.
                                            -   
