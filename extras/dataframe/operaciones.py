import pandas as pd

df_examen = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")
print(df_examen)

#Sumar valores de una columna. Se puede con método sum() o con la función sum()
suma = df_examen['math score'].sum()
print(suma)

#Tambien se puede contar (count), pedir promedio (mean), mediana (median), moda (mode), desviación estándar (std), varianza (var), máximo (max) y mínimo (min)

# Sacar el promedio de los primeros 5 valores de math score
promedio_5 = df_examen['math score'].head(5).mean()
print(promedio_5)

#Sumar valores de varias columnas
sumar_filas = df_examen['math score'] + df_examen['reading score'] + df_examen['writing score']
print(sumar_filas)

#Sacar promedio de filas de varias columnas
promedio_filas = round((df_examen['math score'] + df_examen['reading score'] + df_examen['writing score']) / 3, 2)
print(promedio_filas)

#Mostrar solo los promedios superiores a 70
promedios_altos = promedio_filas[promedio_filas > 70]
print(promedios_altos)

df_examen['average'] = round((df_examen['math score'] + df_examen['reading score'] + df_examen['writing score']) / 3, 2) 
print(df_examen)