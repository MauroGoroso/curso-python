import pandas as pd
import numpy as np

df_pc = pd.read_csv("laptop_price.csv", encoding="latin-1")

# Filtrado de datos

# Encontrar filas que tengan "Apple" en la columna "Company"
apple_compay = df_pc["Company"] == "Apple"
print(apple_compay.count())

# Filtrar dataframe basado en la condicion
df_apple = df_pc[df_pc["Company"] == "Apple"] #Solo aparecen las columnas que cumplen la condic.
print(df_apple)


# Verificar qué compañías están en la columna con value.count("nombre_columna")
columnas = df_pc["Company"].value_counts("Company")
print(columnas)

# ENCONTRAR QUE FILAS NO TIENEN "HP" EN LA COLUMNA "COMPANY"
no_hp = df_pc["Company"] != "HP"
print(no_hp)

#FILTRAR DATA BASADO EN LA CONDICION
df_hp = df_pc[df_pc["Company"] != "HP"]
print(df_hp)

# ENCONTRAR LAPTOP SUPERIORES A 2000 EUROS
mas_2mil = df_pc["Price_euros"] > 2000
print(mas_2mil)

# FILTRAR BASADO EN LA CONDICIÓN
print(df_pc[df_pc["Price_euros"] > 2000])

# Crear columnas basado en la condicion (np.where)
print(np.where(df_pc["Price_euros"] >= 2000, "Cara", "Barata"))

#Añadir nueva columna
df_pc["Price_category"] = np.where(df_pc["Price_euros"] >= 2000, "Cara", "Barata")

print(df_pc)

#Contar valores de nueva columna
print(df_pc.value_counts("Price_category"))

# CREAR ARRAY BASADO EN TAMAÑO DE PANTALLA (INCHES)
np.where(df_pc["Inches"] > 15,"Grande", "Pequeña")

#Añadir nueva columna
df_pc["Screen size"] = np.where(df_pc["Inches"] > 15,"Grande", "Pequeña")
print(df_pc)

#Mostrar primeras 5 filas
print(df_pc["Screen size"].head())

# Contar valores de la columna
print(df_pc.value_counts("Screen size"))

# Filtrar basado en multiples condiciones. 
# OPERADORES &, |
print((df_pc["Inches"] > 15) & (df_pc["Price_euros"] > 2000))

#Encontrar laptos hp o lg
print(df_pc[((df_pc["Company"] == "HP") | (df_pc["Company"] == "Apple")) & (df_pc["Price_euros"] > 2000)])


# Crear un array basado en multiples niveles de prepcios

condiciones = [
    df_pc["Price_euros"] > 3000,
    (df_pc["Price_euros"] > 2000) & (df_pc["Price_euros"] <= 3000),
    (df_pc["Price_euros"] <= 2000) & (df_pc["Price_euros"] > 800),
    df_pc["Price_euros"] <= 800
]

valores = ["Muy caro", "Caro", "Barato", "Muy barato"]

#Añadir a una nueva columna
df_pc["Niveles"] = np.select(condiciones, valores, default="Sin dato")
print(df_pc)

print(df_pc.value_counts("Niveles"))

#Crear array con multiples valores(tamaños) de pantalla
# muy grande > 16, grande >14, pequeño >12, muy pequeño <12

tamaños = [
    df_pc["Inches"] > 16,
    (df_pc["Inches"] <= 16) & (df_pc["Inches"] > 14),
    (df_pc["Inches"] <= 14) & (df_pc["Inches"] > 12),
    df_pc["Inches"] <= 12
]

valores_pantalla = ["Muy grande", "Grande", "Pequeña", "Muy pequeña"]

df_pc["Screen size"] = np.select(tamaños, valores_pantalla, default="Sin dato")
print(df_pc)

print(df_pc.value_counts("Screen size"))

# FILTRADO SIMPLE isin()

# Seleccionar pc apple o HP
print(df_pc["Company"].isin(["Apple", "HP"]))

#Filtrando df
print(df_pc[df_pc["Company"].isin(["Apple", "HP"])])

# FILTRADO MÚLTIPLE
# Encontrar notebook o ultrabook Apple o HP
filtro_1 = df_pc["TypeName"].isin(["Ultrabook", "Notebook"])
filtro_2 = df_pc["Company"].isin(["Apple", "HP"])
print(df_pc[filtro_1 & filtro_2])

# DUPLICATED() Encontrar valores duplicados
print(df_pc.duplicated("laptop_ID").value_counts()) 

# Duplicados en 2 o más columnas
duplicados = df_pc.duplicated(["Product", "TypeName", "Inches"])

#Filtrado
print(df_pc[duplicados].sort_values(["Product", "TypeName"]))

# Ordenar df ascendente por compañia y tamaño de pantalla 
# Más pequños primeros, más grandes último
print(df_pc.sort_values(["Company", "Inches"]))

df_pc = df_pc.sort_values(["Company", "Inches"])

df_duplicados = df_pc.drop_duplicates(["Company"], keep="first")
df_pantallas_grandes = df_pc.drop_duplicates(["Company"], keep="last")
print(df_duplicados)
print(df_pantallas_grandes)



