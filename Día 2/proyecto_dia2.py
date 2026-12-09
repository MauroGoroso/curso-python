partidos = [
    {"local": "Leones",   "visitante": "Halcones", "gl": 2, "gv": 1},
    {"local": "Toros",    "visitante": "Pumas",    "gl": 0, "gv": 0},
    {"local": "Halcones", "visitante": "Toros",    "gl": 3, "gv": 1},
    {"local": "Pumas",    "visitante": "Leones",   "gl": 1, "gv": 1},
    {"local": "Leones",   "visitante": "Toros",    "gl": 2, "gv": 0},
    {"local": "Pumas",    "visitante": "Halcones", "gl": 0, "gv": 2},
]

tabla = {}  # {"Leones": {"PJ": 0, "G": 0, "E": 0, "P": 0, "GF": 0, "GC": 0, "Pts": 0}, ...}

for p in partidos:
    local = p["local"]
    visitante = p["visitante"]

    if local not in tabla:
        tabla[local] = {"PJ": 0, "G": 0, "E": 0, "P": 0, "GF": 0, "GC": 0, "Pts": 0}

    # TU TURNO: escribí el mismo if, pero para el visitante

for equipo, datos in tabla.items():
    print(equipo, datos)
    
    # TODO 2: sumar partidos jugados, goles a favor y goles en contra a los dos equipos
    
    
    # TODO 3: con if/elif/else, asignar G/E/P y los puntos (3 por victoria, 1 por empate)


# TODO 4: ordenar por puntos y, si empatan, por diferencia de gol (GF - GC)
# TODO 5: imprimir la tabla con su posición

#Solución completa (arranca la tabla de cero para no mezclar con lo de arriba)
tabla = {}

for p in partidos:
    local = p["local"]
    visitante = p["visitante"]
    gl = p["gl"]
    gv = p["gv"]

    # TODO 1: si el equipo no está en la tabla, se agrega con todo en 0
    for equipo in (local, visitante):
        if equipo not in tabla:
            tabla[equipo] = {"PJ": 0, "G": 0, "E": 0, "P": 0, "GF": 0, "GC": 0, "Pts": 0}

    # TODO 2: partidos jugados, goles a favor y en contra
    tabla[local]["PJ"] += 1
    tabla[visitante]["PJ"] += 1
    tabla[local]["GF"] += gl        # el local hizo gl goles
    tabla[local]["GC"] += gv        # y le hicieron gv
    tabla[visitante]["GF"] += gv    # al visitante, al revés
    tabla[visitante]["GC"] += gl

    # TODO 3: resultado y puntos
    if gl > gv:                     # gana el local
        tabla[local]["G"] += 1
        tabla[local]["Pts"] += 3
        tabla[visitante]["P"] += 1
    elif gl < gv:                   # gana el visitante
        tabla[visitante]["G"] += 1
        tabla[visitante]["Pts"] += 3
        tabla[local]["P"] += 1
    else:                           # empate: 1 punto para cada uno
        tabla[local]["E"] += 1
        tabla[local]["Pts"] += 1
        tabla[visitante]["E"] += 1
        tabla[visitante]["Pts"] += 1

# TODO 4: ordenar por puntos y, si empatan, por diferencia de gol
# el lambda devuelve una tupla (puntos, diferencia): compara primero los puntos y, si empatan, la diferencia
posiciones = sorted(
    tabla.items(),
    key=lambda x: (x[1]["Pts"], x[1]["GF"] - x[1]["GC"]),
    reverse=True,
)

#El mismo paso realizado con función
# def criterio(x):
#     puntos = x[1]["Pts"]
#     diferencia = x[1]["GF"] - x[1]["GC"]
#     return (puntos, diferencia)

# posiciones = sorted(tabla.items(), key=criterio, reverse=True)

# TODO 5: imprimir la tabla con su posición
print(f"{'#':<3}{'Equipo':<10}{'PJ':>4}{'G':>4}{'E':>4}{'P':>4}{'GF':>4}{'GC':>4}{'DG':>5}{'Pts':>5}")
for posicion, (equipo, d) in enumerate(posiciones, start=1):
    dg = d["GF"] - d["GC"]
    print(f"{posicion:<3}{equipo:<10}{d['PJ']:>4}{d['G']:>4}{d['E']:>4}{d['P']:>4}"
          f"{d['GF']:>4}{d['GC']:>4}{dg:>+5}{d['Pts']:>5}")
