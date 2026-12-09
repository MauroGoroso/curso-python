import numpy as np
import pandas as pd

data = {
    
    "Nombre": ["Juan", "María", "Pedro", "Ana", "Luis", "Sofía"],
    "Edad": [25, 30, 35, 28, 33, 29],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla", "Madrid", "Barcelona"],
    "Puntuacion": [85, 90, 78, 92, 88, 95]
}

df = pd.DataFrame(data)
print(df)

#Agrupación de datos por la columna "Ciudad"
grupo = df.groupby("Ciudad")
print(grupo.groups)

#Aprovechando la variable grupo, podemos hacer operaciones matematicas sobre las otras columnas. Ej: Promedio de edad y suma de puntuaciones por ciudad
suma_grupos = grupo.agg({
    "Edad": "mean",
    "Puntuacion": "sum"
})

print(suma_grupos)

#Definir una función personalizada para aplicar a cada grupo
def rango(series):
    return series.max() - series.min()

data_personalizada = grupo.agg({
    "Edad": rango,
    "Puntuacion": rango
})

print(data_personalizada)


#Agregar columna categoria
data["Categoria"] = ["A", "B", "A", "B", "A", "B"]
df = pd.DataFrame(data)
print(df)

#Agrupar datos por Ciudad y Categoria
agrupar = df.groupby(["Ciudad", "Categoria"])
print(agrupar.groups)