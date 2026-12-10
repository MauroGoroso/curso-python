goles = [2, 0, 3, 1, 1]          # goles de un equipo en 5 fechas
goles.append(4)                  # agrega la fecha 6
print(goles[0])                  # 2 -> primera fecha
print(goles[-1])                 # 4 -> última fecha
print(goles[1:3])                # [0, 3] -> fechas 2 y 3
print(len(goles), sum(goles), max(goles))   # 6 11 4
print(sorted(goles, reverse=True))          # [4, 3, 2, 1, 1, 0]

#Tuplas: como las listas, pero no se pueden modificar. Sirven para datos fijos, como un resultado.

resultado = ("Leones", 2, "Halcones", 1)
local, goles_local, visitante, goles_visitante = resultado   # desempaquetado
print(f"{local} {goles_local} - {goles_visitante} {visitante}")


#Sets: elementos únicos y sin orden
equipos = {"Leones", "Pumas", "Leones", "Toros"}
print(equipos)                   # {'Leones', 'Pumas', 'Toros'} -> sin repetidos
print("Pumas" in equipos)        # True

#Diccionarios: pares de clave y valor
jugador = {"nombre": "Pérez", "goles": 12, "partidos": 18}
print(jugador["nombre"])          # Pérez
print(jugador["goles"])           # 12
print(jugador["partidos"])        # 18
print(jugador.get("asistencias", 0))  # 0 -> no existe la clave "asistencias", devuelve cero si la variable no existe
jugador["goles"] = 14
print(jugador)                    # {'nombre': 'Pérez', 'goles': 14, 'partidos': 18}

for clave, valor in jugador.items():
    print(f"{clave}: {valor}")
    
#Condicionales: if / elif / else
gl, gv = 1, 1
if gl > gv:
    print("Gana el local")
elif gl < gv:
    print("Gana el visitante")
else:
    print("Empate")
    

#Bucles: for, enumerate y range
for fecha, gol in enumerate(goles, start=1):
    if gol == 0:
        print(f"Fecha {fecha}: no hubo goles")

#Ejercicios
# 1) Rendimiento por fecha. Con goles = [2, 0, 3, 1, 1, 0, 4, 2], calculá el total, el promedio, en qué fecha hizo más goles (empezando a contar desde 1) y en cuántas fechas no convirtió.

goles = [2, 0, 3, 1, 1, 0, 4, 2]
contador_cero = 0

print(f"En {len(goles)} fechas hunbo: {sum(goles)} goles")  # Total de goles
print(f"El promedio de gol por fecha es de: {sum(goles) / len(goles):.2f}")  # Promedio de goles por fecha
print(f"La fecha {goles.index(max(goles)) + 1} fue la que más goles hizo ({max(goles)} goles)")  # Fecha con más goles

for f, g in enumerate(goles, start=1):
    if g == 0:
        contador_cero += 1
print(f"En {contador_cero} fechas no convirtió goles")  # Cantidad de fechas sin goles

#2 Equipos únicos. Con una lista de tuplas (local, visitante) de 6 partidos, armá un set con todos los equipos y mostrá cuántos son.

#Armando lista de tuplas
partidos = [
    ("Central", "Boca"),
    ("River", "Independiente"),
    ("Boca", "River"),
    ("Racing", "Central"),
    ("Independiente", "San Lorenzo"),
    ("San Lorenzo", "Racing"),
]

#Declarando el conjunto
equipos_unicos = set()
for local, visitante in partidos:   # desempaquetado de cada tupla
    equipos_unicos.add(local)       # Asignando 1º valor de la tupla como local
    equipos_unicos.add(visitante)   # Asignando 2º valor de la tupla como visitante

#Mostrando conjunto
print(equipos_unicos)


# 3) Goleadores. Con goleadores = {"Pérez": 12, "Gómez": 15, "Díaz": 9, "Ruiz": 15}, mostrá el top 3 ordenado de mayor a menor. Pista: sorted(goleadores.items(), key=lambda x: x[1], reverse=True); el lambda lo vemos en detalle mañana.

goleadores = {"Pérez": 12, "Gómez": 15, "Díaz": 9, "Ruiz": 15}

top_goleadores = sorted(goleadores.items(), key=lambda x: x[1], reverse=True)
print(top_goleadores)               # lista completa de tuplas (nombre, goles), ordenada

#Mostrando solo el top 3
for posicion, (goleador, goles) in enumerate(top_goleadores[:3]):
    print(f"{posicion + 1}º puesto: {goleador}: {goles}")


#4) Clasificar resultados. Con una lista de tuplas (goles_local, goles_visitante), generá otra lista con "L", "E" o "V" según el resultado de cada partido.

#Lista de resultados (goles_local, goles_visitante)
marcadores = [(2, 1), (0, 0), (1, 3), (4, 0), (2, 2), (0, 1)]

#Armando la lista de resultados
resultados = []
for gl, gv in marcadores:           # desempaquetado de cada tupla
    if gl > gv:
        resultados.append("L")      # gana el local
    elif gl < gv:
        resultados.append("V")      # gana el visitante
    else:
        resultados.append("E")      # empate

print(resultados)

#5) Racha más larga. Con ["G", "E", "G", "G", "G", "P", "G"], calculá la racha más larga de victorias seguidas. El resultado correcto es 3.

#Solución: dos contadores, la racha actual y la mejor racha vista
partidos = ["G", "E", "G", "G", "G", "P", "G"]
racha_actual = 0
racha_maxima = 0

for partido in partidos:
    if partido == "G":
        racha_actual += 1                   # sigue la racha: suma 1
        if racha_actual > racha_maxima:
            racha_maxima = racha_actual     # nuevo récord
    else:
        racha_actual = 0                    # empate o derrota: la racha se corta

print(f"La racha más larga de victorias es de {racha_maxima} partidos")