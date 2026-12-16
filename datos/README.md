# Datos

## `sesiones_ejemplo.csv`

Ejemplo mínimo de partida, con las dos primeras sesiones reales de mi Fase 0
tal como quedaron registradas en mi ejercicio del máster (diciembre de 2026):

- 1 dic: sesión sin impacto, 47 min. La zona va vacía a propósito: esa sesión
-   no traía zona registrada, y trabajar con un dato que falta es parte del
-     ejercicio.
- - 3 dic: bici, 27 min.
 
  - Columnas: `fecha` (AAAA-MM-DD), `tipo`, `minutos`, `zona` (puede ir vacía).
 
  - ## Cómo usar mis datos completos
  - El script busca primero `datos/sesiones.csv`. Cuando exporte mi historial
  - completo, lo guardo con ese nombre y las mismas columnas, y el análisis se
  - repite sin tocar el código. Ese archivo no se sube al repo: es mi historial
  - entero, no un ejemplo.
 
  - ## El sueño
  - `analisis_sueno.py` espera un `datos/sueno.csv` con columnas
  - `fecha,horas_en_cama`. Todavía no lo he exportado noche a noche; de momento
  - solo tengo el dato agregado de mi ejercicio: 6 noches con una media cercana
  - a 8,8 h en cama. Cuando tenga el detalle, el script calcula totales y avisa
  - de lo que una media esconde (la noche más corta y la más larga).
  - 
