from pathlib import Path
import pandas as pd

carpeta = Path(__file__).parent / "data" / "raw"
carpeta.mkdir(parents=True, exist_ok=True)   # crea data/raw si no existe

temporadas = ["1516", "1617", "1718", "1819", "1920", "2021", "2122", "2223", "2324", "2425"]
cols = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR", "HS", "AS", "HST", "AST"]

for t in temporadas:
    url = f"https://football-data.co.uk/mmz4281/{t}/E0.csv"
    df_t = pd.read_csv(url)
    df_t.to_csv(carpeta / f"E0_{t}.csv", index=False)
    #
    
 # Paso 2: concat para unir todo en un solo DataFrame

# A partir de acá empieza el script del día:

lista = []
for t in temporadas:
    df_t = pd.read_csv(carpeta / f"E0_{t}.csv", usecols=cols)
    df_t["Temporada"] = f"20{t[:2]}/{t[2:]}"    # "1516" -> "2015/16"
    lista.append(df_t)

partidos = pd.concat(lista, ignore_index=True)
print(partidos.shape)                                  # tiene que dar 3800 filas
print(partidos["Temporada"].value_counts().sort_index())   # 380 por temporada


# Fechas y valores nulos
partidos["Date"] = pd.to_datetime(partidos["Date"], dayfirst=True, format="mixed")
print(partidos["Date"].min(), partidos["Date"].max())

print(partidos.isna().sum())          # cantidad de valores faltantes por columna
partidos = partidos.dropna(subset=["HomeTeam", "FTHG"])   # elimina filas vacías, si las hubiera


# Paso 4: groupby por temporada
partidos["TotalGoles"] = partidos["FTHG"] + partidos["FTAG"]

por_temporada = partidos.groupby("Temporada").agg(
    partidos=("TotalGoles", "size"),
    goles=("TotalGoles", "sum"),
    goles_por_partido=("TotalGoles", "mean"),
    pct_victorias_local=("FTR", lambda s: (s == "H").mean() * 100),
).round(2)

print(por_temporada)

""" Qué tenés que entender: groupby sigue tres pasos, separar, aplicar y combinar:

Separa los 3800 partidos en 10 grupos, uno por temporada.
Calcula las métricas en cada grupo.
Junta los resultados en una tabla nueva.

Mirá el porcentaje de victorias locales de 2020/21. Fue la temporada que se jugó sin público por la pandemia. Esa pregunta, si la ventaja de local cambió sin público, es el centro del Proyecto 1 y la vas a responder con estadística el día 11. """

# Paso 5: pasar a "una fila por equipo y partido
"""
Para calcular estadísticas por equipo hay un problema: cada equipo aparece a veces en HomeTeam y a veces en AwayTeam. La solución es armar dos vistas, una del local y otra del visitante, con las mismas columnas, y apilarlas. Es la misma idea del día 3, cuando pasabas los goles invertidos para el visitante. """

local = partidos[["Temporada", "HomeTeam", "FTHG", "FTAG"]].rename(
    columns={"HomeTeam": "Equipo", "FTHG": "GF", "FTAG": "GC"})

visita = partidos[["Temporada", "AwayTeam", "FTAG", "FTHG"]].rename(
    columns={"AwayTeam": "Equipo", "FTAG": "GF", "FTHG": "GC"})

largo = pd.concat([local, visita], ignore_index=True)
print(largo.shape)   # 7600 filas: cada partido aparece dos veces, una por equipo

# Paso 6: goles por equipo y temporada
""" TU TURNO: con largo.groupby(["Temporada", "Equipo"]).agg(...), calculá para cada equipo y temporada los partidos jugados (PJ), los goles a favor (GF) y los goles en contra (GC). Después agregá la columna DG (diferencia de gol). Usá .reset_index() al final para que Temporada y Equipo vuelvan a ser columnas comunes. """

calculos = largo.groupby(["Temporada", "Equipo"]).agg(
    PJ= ("GF", "size"),
    Goles_favor=("GF", "sum"),
    Goles_contra=("GC", "sum")
).reset_index()

calculos["DG"]= calculos["Goles_favor"] - calculos["Goles_contra"]

print(calculos)

# Paso 7: merge para cruzar con la tabla de campeones
# Creá a mano un DataFrame con los campeones de cada temporada:

campeones = pd.DataFrame({
    "Temporada": ["2015/16", "2016/17", "2017/18", "2018/19", "2019/20",
                  "2020/21", "2021/22", "2022/23", "2023/24", "2024/25"],
    "Equipo": ["Leicester", "Chelsea", "Man City", "Man City", "Liverpool",
               "Man City", "Man City", "Man City", "Man City", "Liverpool"],
})

goles_campeones = campeones.merge(calculos, on=["Temporada", "Equipo"], how="left")
print(goles_campeones)

""" Qué tenés que entender: merge une dos tablas por columnas en común, igual que un JOIN de SQL. Con how="left" se conservan todas las filas de campeones aunque no encuentren coincidencia. Si en algún equipo te aparece NaN, el nombre no coincide con cómo está escrito en el archivo; revisalo con partidos["HomeTeam"].unique(). """

# Pregunta para responder en un comentario del script: ¿qué campeón tuvo la mejor diferencia de gol en estas 10 temporadas?
mejor_diferencia = goles_campeones.loc[goles_campeones["DG"].idxmax()]
print(mejor_diferencia)