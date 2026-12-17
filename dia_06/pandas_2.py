import pandas as pd
import numpy as np

df = pd.read_csv("players_20.csv")

# Fijar indice
df.set_index("short_name", inplace=True)

#Seleccionar columnas deseadas 
df_futbolistas = df[["long_name", "age", "dob", "height_cm", "weight_kg", "nationality", "club"]]
print(df_futbolistas)

# Seleccionar un valor

#Obtener data sobre messi
print(df_futbolistas.loc["L. Messi"])

# Obtener el tamaño de messi
print(f"Messi mide: {df_futbolistas.loc["L. Messi", "height_cm"]}cm")

# Obtener el peso de CR7
print(f"Cristiano pesa: {df_futbolistas.loc["Cristiano Ronaldo", "weight_kg"]}kg")

# Obtener todas las filas dentro de la columna height_cm
print(df_futbolistas.loc[:, "height_cm"])

# Obtener todas las columnas que corresponden a L.Messi
print(df_futbolistas.iloc[0,:])

# SELECCIONAR CON UNA LISTA DE VALORES

# Obtener data de Messi y CR7
messi_cr7 = df_futbolistas.loc[["L. Messi" , "Cristiano Ronaldo"]]
print(messi_cr7)

# Obtener estatura de ambos
print(df_futbolistas.loc[["L. Messi" , "Cristiano Ronaldo"], "height_cm"])

# Obtener tamaño y peso de messi
messi_kg_cm = df_futbolistas.loc["L. Messi", ["height_cm", "weight_kg"]]
print(messi_kg_cm)

# Obtener tamaño y peso de messi y CR7
print(df_futbolistas.loc[["L. Messi" , "Cristiano Ronaldo"], ["height_cm", "weight_kg"]])

# Selecciona un rango de datos con SLICE :
# En pandas tanto el start como el stop, son INCLUYENTES
print(df_futbolistas.loc[:, "age":"club"]) #Incluye la edad e incluso el club

# Obtener primeros 10 jugadores de la lista
print(df_futbolistas.index[:10])

# SELECCIONAR CONDICIONES
# Seleccionar jugadores por arriba del 1.80
altos = df_futbolistas[df_futbolistas["height_cm"] >= 180]
print(altos)

# Seleccionar jugadores arriba de 1.80cm y argentinos
altos_argentinos = df_futbolistas[(df_futbolistas["height_cm"] >= 180) & (df_futbolistas["nationality"] == "Argentina")]
print(altos_argentinos)

# Para hacer lo mismo con loc
print(df_futbolistas.loc[(df_futbolistas["height_cm"] >= 180) & (df_futbolistas["nationality"] == "Argentina"),:])

# FIJAR VALORES A UNA CELDA

# Actualizar estatura de messi
df_futbolistas.loc["L. Messi", "height_cm"] = 175
print(df_futbolistas)

# Fijar valor a toda una columna
df_futbolistas["weight_kg"] = 130
print(df_futbolistas)

# Fijar valores a multiples celdas
df_futbolistas.loc[["L. Messi", "Cristiano Ronaldo"], "height_cm"] = 175

# Eliminar fila con drop. Con parametro axis= o index=
df_futbolistas.drop("L. Messi", axis=0)
df_futbolistas.drop(index=["L. Messi"])

# Método Sample()
# Extrar 10 elementos aleatorios de la columna "nationality"
print(df_futbolistas["nationality"].sample(10))

# Extraer el 20% de la muestra del df
print(df_futbolistas.sample(frac=0.2))

# Método Query()

# Seleccionar jugadores mayores a 34 años
print(df_futbolistas.query("age > 34")) # La condicion entera va entre comillas

# Escribir el equivalente al slicing booleano
print(df_futbolistas[df_futbolistas["age"] > 34])

# Seleccionar jugadores de Italia mayores a 34 años
print(df_futbolistas.query("age>34 and nationality == 'Italy'")) 

# Escribir el equivalente al slicing booleano
print(df_futbolistas[(df_futbolistas["age"] > 34) & (df_futbolistas["nationality"]== "Italy")])

# Agregar operador de negación al primer ejemplo
print(df_futbolistas.query("not (age>34)"))

## Escribir el equivalente al slicing booleano
print(df_futbolistas[~(df_futbolistas["age"] >34)])

# Seleccionar jugadores que nacieron antes de 1990

# Revisar los tipos de datos de las columnas para saber como trabajarlas
print(df_futbolistas.dtypes)

# Convertir el tipo de dato de la columna "dob" = fecha de nacimiento
df_futbolistas["dob"] = pd.to_datetime(df_futbolistas["dob"])

print(df_futbolistas.query("dob.dt.year < 1990"))

# Escribir equivalente slicing booleano
print(df_futbolistas[df_futbolistas["dob"].dt.year < 1990])


# Método Apply()

# Funcion Lambda()

# Funcion basica
def sum_values(a,b):
    return a+b

# lambda (una linea)
sumar_lambda = lambda a,b: a + b
print(sumar_lambda(2,4))

# Usar apply y  lambda para convertir columna height a metros
df_futbolistas["height_cm"].apply(lambda x: x/100)
print(df_futbolistas["height_cm"].apply(lambda x: x/100))

# Usar lambda para convertir "long name" en mayúscula
df_futbolistas["long_name"].apply(lambda x: x.upper())
print(df_futbolistas["long_name"].apply(lambda x: x.upper()))

# Alternativa con atributo str
df["long_name"].str.upper()

# Aplicar función lambda para calcular IMC
df_futbolistas.apply(lambda x: x["weight_kg"] / ((x["height_cm"]/100)**2), axis=1)
print(df_futbolistas.apply(lambda x: x["weight_kg"] / ((x["height_cm"]/100)**2), axis=1))

