# Análisis de sueño
# Lee datos/sueno.csv (columnas: fecha, horas_en_cama) y calcula
# el total y la media. También enseña lo que una media esconde:
# la noche más corta y la más larga del periodo.
#
# Uso: python3 analisis_sueno.py
# Si el CSV no existe, explica cómo crearlo y termina sin fallar.

import csv
import os

RUTA_SUENO = os.path.join(os.path.dirname(__file__), "datos", "sueno.csv")


def main():
      if not os.path.exists(RUTA_SUENO):
                print("Todavía no hay datos/sueno.csv.")
                print("De momento solo tengo el agregado de mi ejercicio del máster:")
                print("6 noches con una media cercana a 8,8 h en cama.")
                print("Cuando exporte el detalle noche a noche, este script")
                print("calculará el total, la media y las noches extremas.")
                return

      noches = []
      with open(RUTA_SUENO, newline="", encoding="utf-8") as fichero:
                lector = csv.DictReader(fichero)
                for fila in lector:
                              noches.append(
                                                {"fecha": fila["fecha"], "horas": float(fila["horas_en_cama"])}
                              )

            total = 0
    for noche in noches:
              total += noche["horas"]
          media = total / len(noches)

    mas_corta = min(noches, key=lambda n: n["horas"])
    mas_larga = max(noches, key=lambda n: n["horas"])

    print(f"Noches analizadas: {len(noches)}")
    print(f"Horas totales en cama: {total:.1f}")
    print(f"Media por noche: {media:.1f} h")
    print(f"Noche más corta: {mas_corta['fecha']} ({mas_corta['horas']} h)")
    print(f"Noche más larga: {mas_larga['fecha']} ({mas_larga['horas']} h)")
    # La media sola esconde esto: dos semanas con la misma media
    # pueden ser muy distintas si una tiene noches de 5 h y de 11 h.
    # Además, tiempo en cama no es lo mismo que tiempo dormido.


if __name__ == "__main__":
      main()
