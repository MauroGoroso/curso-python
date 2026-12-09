import pandas as pd

#Leyendo archivo CSV
df_csv = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")
print(df_csv)

# Mostrar las primeras filas del DataFrame
print(df_csv.head())

# Mostrar las últimas filas del DataFrame
print(df_csv.tail())

# Mostrar información general del DataFrame
print(df_csv.info())

# Atributo shape para obtener las dimensiones del DataFrame
print(df_csv.shape)