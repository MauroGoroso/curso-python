from futbol import RUTA_PARTIDOS, leer_partidos, resultado, armar_tabla, ordenar_tabla, imprimir_tabla

partidos = leer_partidos(RUTA_PARTIDOS)
print(f"Partidos leídos: {len(partidos)}")

goles_por_partido = [p["gl"] + p["gv"] for p in partidos]
print(f"Goles totales: {sum(goles_por_partido)}")
print(f"Promedio de goles por partido: {sum(goles_por_partido) / len(partidos):.2f}")

resultados = [resultado(p["gl"], p["gv"]) for p in partidos]
print(f"Victorias locales: {resultados.count('L')}, empates: {resultados.count('E')}, "
      f"victorias visitantes: {resultados.count('V')}")

print()
tabla = ordenar_tabla(armar_tabla(partidos))
imprimir_tabla(tabla)

print()
# TU TURNO: con una comprensión de lista, armá la lista de equipos con diferencia de gol positiva
positivos = []

# for equipo, datos in tabla:
#     if datos["GF"] - datos["GC"] > 0:
#         positivos.append(equipo)
            # En una comprensión el primer valor es el que querés guardar en la lista (EQUIPO)
positivos = [equipo for equipo,datos in tabla if datos["GF"] - datos["GC"] > 0]

print(f"Equipos con diferencia de gol positiva: {positivos}")