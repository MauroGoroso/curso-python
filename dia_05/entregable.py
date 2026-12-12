import pandas as pd

df_futbol = pd.read_csv("E0.csv")
print(df_futbol)


print(df_futbol.shape)            # (filas, columnas): tiene que haber 380 filas
print(df_futbol.head())           # primeras 5 filas
print(df_futbol.columns.tolist()) # nombres de todas las columnas
print(sorted(df_futbol["HomeTeam"].unique()))   # los 20 equipos, tal como están escritos en el archivo

columnas = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR", "HS", "AS", "HST", "AST"]
partidos = df_futbol[columnas].copy()
partidos["TotalGoles"] = partidos["FTHG"] + partidos["FTAG"]   # suma vectorizada, igual que en NumPy
print(partidos.head())


#ILOC(trabaja con posicion, o sea con nº) E LOC(trabaja con nombres de columnas y condiciones)
print(partidos.iloc[0])                    # primera fila, por posición
print(partidos.iloc[0, 1])                 # fila 0, columna 1 (por posición)
print(partidos.loc[0, "HomeTeam"])         # fila con índice 0, columna por nombre
print(partidos.loc[partidos["FTHG"] >= 4, ["HomeTeam", "AwayTeam", "FTHG"]])   # filtro y columnas a la vez


# Victorias del local
print((partidos["FTR"] == "H").sum())

#Partidos con 5 o más goles
print(partidos["TotalGoles"] >= 5)

# Filtrando el dato
print(partidos[partidos["TotalGoles"] >= 5])

#Todos los partidos de un equipo como local o visitante
equipo = partidos[(partidos["HomeTeam"] == "Man City") | (partidos["AwayTeam"] == "Man City")]  
print(f"Los partidos que jugó el equipo en la temporada fueron: {len(equipo)} partidos")


# Los 5 partidos con más goles
print(partidos.sort_values("TotalGoles", ascending=False).head(5))

# Porcentaje de victorias locales, empates y victorias visitantes
#NORMALIZE: ambia cantidades por proporciones. En vez de contar cuántas veces aparece cada valor, te dice qué parte del total representa
print(partidos["FTR"].value_counts(normalize=True).round(3))

""" Paso 7: TU TURNO, la campaña del campeón


Separá local = partidos[partidos["HomeTeam"] == equipo] y visita = partidos[partidos["AwayTeam"] == equipo].
Como local gana cuando FTR == "H"; como visitante gana cuando FTR == "A".
Los goles a favor son FTHG cuando juega de local y FTAG cuando juega de visitante.

Cómo verificar que está bien: el resultado oficial es conocido. El Liverpool terminó 1.º en la Premier League 2024/25 con 25 victorias, 9 empates y 4 derrotas, 86 goles a favor, 41 en contra y 84 puntos. Si tu código da exactamente esos números, tu filtrado es correcto.
statmuse """


# Calculá para el Liverpool: partidos ganados, empatados y perdidos, goles a favor, goles en contra y puntos.

liverpool_local = partidos[(partidos["HomeTeam"] == "Liverpool")] 
liverpool_visitante = partidos[(partidos["AwayTeam"] == "Liverpool")]

# Ganados
ganados_local = liverpool_local["FTR"] == "H"
ganados_visitante = liverpool_visitante["FTR"] == "A"

# Empates
empates_local = liverpool_local["FTR"] == "D"
empates_visitante = liverpool_visitante["FTR"] == "D"

# Derrotas
derrota_local = liverpool_local["FTR"] == "A"        # de local pierde si gana el visitante
derrota_visitante = liverpool_visitante["FTR"] == "H"  # de visitante pierde si gana el local

#Goles a favor
goles_favor_1 = liverpool_local["FTHG"].sum()
goles_favor_2 = liverpool_visitante["FTAG"].sum()

#Goles en contra
goles_contra_1 = liverpool_local["FTAG"].sum()
goles_contra_2 = liverpool_visitante["FTHG"].sum()

#Puntos obtenidos
puntos = (ganados_local.sum() + ganados_visitante.sum())*3 + (empates_local.sum()+empates_visitante.sum())


print(f"Liverpool tuvo {ganados_local.sum() + ganados_visitante.sum()} victorias en el torneo")
print(f"        {empates_local.sum()+empates_visitante.sum()} empates")
print(F"        Y {derrota_local.sum()+derrota_visitante.sum()} derrotas")
print(f"Tuvo {goles_favor_1+goles_favor_2} goles a favor")
print(f"Tuvo {goles_contra_1+goles_contra_2} goles en contra")
print(f"Obtuvo {puntos} puntos")

""" Paso 8: tu equipo

Repetí el paso 7 con otro equipo que elijas y comparalo con la tabla oficial. Si convertís el paso 7 en una función campania(partidos, equipo), este paso te lleva una línea, y practicás lo del día 3. """


def campania(partidos, equipo):
    """Devuelve un diccionario con la campaña de un equipo en la temporada."""
    local = partidos[partidos["HomeTeam"] == equipo]
    visita = partidos[partidos["AwayTeam"] == equipo]

    ganados = (local["FTR"] == "H").sum() + (visita["FTR"] == "A").sum()
    empates = (local["FTR"] == "D").sum() + (visita["FTR"] == "D").sum()
    perdidos = (local["FTR"] == "A").sum() + (visita["FTR"] == "H").sum()

    goles_favor = local["FTHG"].sum() + visita["FTAG"].sum()
    goles_contra = local["FTAG"].sum() + visita["FTHG"].sum()

    puntos = ganados * 3 + empates

    return {
        "Equipo": equipo,
        "PJ": len(local) + len(visita),
        "G": int(ganados),
        "E": int(empates),
        "P": int(perdidos),
        "GF": int(goles_favor),
        "GC": int(goles_contra),
        "DG": int(goles_favor - goles_contra),
        "Pts": int(puntos),
    }


# Verificación: tiene que dar 25 G, 9 E, 4 P, 86 GF, 41 GC, 84 Pts
print(campania(partidos, "Liverpool"))

# Mi equipo (la línea del paso 8)
print(campania(partidos, "Arsenal"))

# Bonus: como la función devuelve un diccionario, se pueden comparar varios equipos en una tabla
equipos = ["Liverpool", "Arsenal", "Man City", "Chelsea"]
tabla = pd.DataFrame([campania(partidos, e) for e in equipos])
print(tabla.sort_values("Pts", ascending=False).to_string(index=False))