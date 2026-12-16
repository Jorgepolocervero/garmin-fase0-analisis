# Análisis de sesiones de entrenamiento (Fase 0)
# Lee un CSV de sesiones y calcula totales, media y sesiones por tipo.
# Sin pandas todavía: bucles y el módulo csv de Python, como estoy aprendiendo.
#
# Uso: python3 analisis_sesiones.py
# Busca datos/sesiones.csv y, si no está, usa datos/sesiones_ejemplo.csv.

import csv
import os

CARPETA_DATOS = os.path.join(os.path.dirname(__file__), "datos")


def leer_sesiones(ruta):
      """Lee el CSV y devuelve una lista de diccionarios (uno por sesión)."""
      sesiones = []
      with open(ruta, newline="", encoding="utf-8") as fichero:
                lector = csv.DictReader(fichero)
                for fila in lector:
                              # La zona puede venir vacía (sesión sin zona registrada):
                              # la dejamos como None en vez de inventar un valor.
                              zona = fila["zona"].strip()
                              sesiones.append(
                                  {
                                      "fecha": fila["fecha"],
                                      "tipo": fila["tipo"],
                                      "minutos": int(fila["minutos"]),
                                      "zona": int(zona) if zona else None,
                                  }
                              )
                      return sesiones


def main():
      ruta_completa = os.path.join(CARPETA_DATOS, "sesiones.csv")
      ruta_ejemplo = os.path.join(CARPETA_DATOS, "sesiones_ejemplo.csv")

    if os.path.exists(ruta_completa):
              ruta = ruta_completa
else:
          ruta = ruta_ejemplo
          print("Ojo: uso el ejemplo de partida (datos/sesiones_ejemplo.csv).")
          print("Son solo las dos primeras sesiones registradas de la Fase 0.\n")

    sesiones = leer_sesiones(ruta)

    # Totales y media, con un bucle como en el ejercicio del máster.
    total_minutos = 0
    for sesion in sesiones:
              total_minutos += sesion["minutos"]
          media = total_minutos / len(sesiones)

    # Sesiones por tipo y sesiones sin zona.
    por_tipo = {}
    sin_zona = 0
    for sesion in sesiones:
              tipo = sesion["tipo"]
              por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
              if sesion["zona"] is None:
                            sin_zona += 1

          print(f"Sesiones analizadas: {len(sesiones)}")
    print(f"Minutos totales: {total_minutos}")
    print(f"Duración media por sesión: {media:.0f} min")
    print("Sesiones por tipo:")
    for tipo, cantidad in por_tipo.items():
              print(f"  - {tipo}: {cantidad}")
          print(f"Sesiones sin zona registrada: {sin_zona}")
    # Entreno sin banda de pecho: no hay pulso real por zonas,
    # así que de estas sesiones no se puede sacar tiempo por zonas.


if __name__ == "__main__":
      main()
  
