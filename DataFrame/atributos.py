#Atributos
import pandas as pd

#Accediento al Df
df_examen = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")
#Mostrando el Df
print(df_examen)

#Atributo shape
#print(df_examen.shape)

# Atributo index
print(df_examen.index)

# Atributo columns
print(df_examen.columns)

# Cambiar nombre a una columna
df_examen.rename(columns={'math score': 'Matemáticas'}, inplace=True)
print(df_examen.columns)

#Obtener el tipo de dato de cada columna
print(df_examen.dtypes)