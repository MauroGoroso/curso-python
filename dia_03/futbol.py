import csv
from pathlib import Path

RUTA_PARTIDOS = Path(__file__).parent / "data" / "partidos.csv"

def leer_partidos(ruta):
    partidos = []
    with open(ruta, encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        
        for fila in lector:
            fila["gl"] = int(fila["gl"])
            fila["gv"] = int(fila["gv"])
            partidos.append(fila)
    return partidos

if __name__ == "__main__":
    partidos = leer_partidos(RUTA_PARTIDOS)
    print(partidos)

def resultado(gl,gv):
    # Devuelve L, V o E según hayan salido en el partido
    if gl > gv:
        return "L"
    elif gl < gv:
        return "V"
    else:
        return "E"
    
def puntos (goles_favor, goles_contra):
    # Puntos que obtiene un equipo: 3 si gana, 1 si empata, 0 si pierde
    if goles_favor > goles_contra:
        return 3
    elif goles_favor < goles_contra:
        return 0
    else:
        return 1
    
    
    
def registrar(tabla, equipo, goles_favor, goles_contra):
    """Suma un partido a las estadísticas de un equipo."""
    if equipo not in tabla:
        tabla[equipo] = {"PJ": 0, "G": 0, "E": 0, "P": 0, "GF": 0, "GC": 0, "Pts": 0}
    e = tabla[equipo]
    e["PJ"] += 1
    e["GF"] += goles_favor
    e["GC"] += goles_contra
    pts = puntos(goles_favor, goles_contra)
    e["Pts"] += pts
    if pts == 3:
        e["G"] += 1
    elif pts == 1:
        e["E"] += 1
    else:
        e["P"] += 1

        print("Volvé a cargar los puntos")
    # TU TURNO: si pts es 3 sumá 1 a "G", si es 1 sumá 1 a "E", si no sumá 1 a "P"


def armar_tabla(partidos):
    tabla = {}
    for p in partidos:
        registrar(tabla, p["local"], p["gl"], p["gv"])
        registrar(tabla, p["visitante"], p["gv"], p["gl"])
    return tabla

# Paso 5: ordenar e imprimir
def ordenar_tabla(tabla):
    return sorted(
        tabla.items(),
        key=lambda item: (item[1]["Pts"], item[1]["GF"] - item[1]["GC"]),
        reverse=True,
    )


def imprimir_tabla(tabla_ordenada):
    for pos, (equipo, d) in enumerate(tabla_ordenada, start=1):
        dg = d["GF"] - d["GC"]
        print(f'{pos}. {equipo:<9} PJ {d["PJ"]}  G {d["G"]}  E {d["E"]}  P {d["P"]}  '
              f'GF {d["GF"]}  GC {d["GC"]}  DG {dg:+d}  Pts {d["Pts"]}')