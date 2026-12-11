import numpy as np

gl = np.array([2, 1, 0, 3, 1, 2, 4, 0, 1, 2, 1, 3, 0, 2, 1, 1, 2, 0, 5, 1])
gv = np.array([1, 1, 2, 2, 0, 0, 1, 0, 3, 2, 1, 0, 0, 1, 2, 1, 3, 1, 0, 1])

total = gl + gv
print("Goles por partido:", total.sum())

#Paso 2: estadísticas generales
# TU TURNO: imprimí el total de goles, la media, el máximo, el mínimo y el desvío estándar      redondeado a 2 decimales. Para redondear, usá round(valor, 2).
print("La media de goles es de: ", total.mean())
print("El máximo de goles en un partido fue de: ", total.max())
print("El mínimo de goles en un partido fue de: ", total.min())
print("El desvío estandar fue de: ", round(total.std(),2))

# Paso 3: indexado booleano

#TU TURNO:


# Cuántos partidos tuvieron más de 3 goles.
mas_de_3 = total > 3
print(mas_de_3)

print(total[mas_de_3])

# En qué fechas fueron. Pista: np.where(condicion)[0] + 1. El + 1 es porque las posiciones empiezan en 0 y las fechas en 1.
fechas_goles = np.where(gl + gv > 3)[0] + 1
print(fechas_goles)


# En qué fecha se hicieron más goles. Pista: argmax.
# Argmax no te dice cual es el valor más grande, sino en que posición está
fecha_mas_goles = total.argmax() + 1
print(fecha_mas_goles)



#Cuántos partidos terminaron 0 a 0
partidos_cero = (total == 0).sum()
print(f"La cantidad de partidos en el torneo que terminaron cero a cero fue de: {partidos_cero} partidos")



#Paso 4: resultados

# Con np.where, generá el array de resultados ("L", "E" o "V").
array_resultados = np.where(gl > gv, "L", np.where(gl < gv, "V", "E"))
print(array_resultados)

# Contá cuántos hay de cada uno.
victorias_locales = (array_resultados == "L").sum()
print(F"Hubo {victorias_locales} victorias locales")

victorias_visitantes = (array_resultados == "V").sum()
print(f"Hubo {victorias_visitantes} victorias visitantes")

empates = (array_resultados == "E").sum()
print(f"Hubo {empates} empates")

# Calculá el porcentaje de victorias locales. Pista: (gl > gv).mean() * 100.
porcentaje_victorias = (gl > gv).mean() * 100
print(f"El porcentaje de victorias locales es de: {porcentaje_victorias}%")

""" Paso 5: local contra visitante con un array 2D

TU TURNO: con np.column_stack, armá la matriz de 20 × 2 y usá axis=0 para obtener el total y el promedio de goles del local y del visitante """

array_partidos = np.column_stack((gl,gv))
print(array_partidos.shape)


# Con np.column_stack, armá la matriz de 20 × 2 y usá axis=0
goles = np.column_stack((gl, gv))

totales = goles.sum(axis=0)
promedios = goles.mean(axis=0)

print(f"Goles totales → Local: {totales[0]}, Visitante: {totales[1]}")
print(f"Promedio por partido → Local: {promedios[0]}, Visitante: {promedios[1]}")

""" Paso 6 (opcional): conectar con lo de ayer """
import sys
from pathlib import Path

# Le decimos a Python que también busque módulos en la carpeta dia_03
CARPETA_DIA_03 = Path(__file__).parent.parent / "dia_03"
sys.path.append(str(CARPETA_DIA_03))

from futbol import leer_partidos, RUTA_PARTIDOS

partidos = leer_partidos(RUTA_PARTIDOS)

# Convertimos los goles del CSV en arrays
gl_csv = np.array([p["gl"] for p in partidos])
gv_csv = np.array([p["gv"] for p in partidos])

media_csv = (gl_csv + gv_csv).mean()
print(f"Media de goles por partido (CSV): {round(media_csv, 2)}")
