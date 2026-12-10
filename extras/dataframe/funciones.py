import pandas as pd

df_examen = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")
print(df_examen)    

#Obtener el valor máximo/minimo index
print(df_examen.index.max())
print(df_examen.index.min())

#Obtener el tipo de dato
print(type(df_examen))

#Redondear valores del Df
print(round(df_examen, 2))
