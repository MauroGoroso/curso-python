#Métodos de un Df
import pandas as pd

df_examen = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")

#Mostrando las primeras 5 filas
df_examen.head()

# Mostrando información sobre el DataFrame
df_examen.info()

# Obteniendo valores estadísticos descriptivos del DataFrame
print(df_examen.describe())

