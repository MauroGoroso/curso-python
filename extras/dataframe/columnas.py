import numpy as np
import pandas as pd

df_examen = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")

print(df_examen)

# Seleccionar una columna con []
#df_columna = df_examen['gender']
#print(df_columna)

#Revisar tipo de dato de la columna
print(type(df_examen['gender']))

#El tipo de dato es Series por lo tanto: 
#Podemos usar los métodos y atributos de la clase Series(index(), head(), tail(), etc)
df_head = df_examen['gender'].head()
print(df_head)


# Seleccionar una columna con el atributo .column
df_columna = df_examen.gender
print(df_columna)

#Si queremos seleccionar columnas con nombre compuesto y espacio no lo podremos hacer con . ya que python no lee los espacios, por lo tanto debemos usar [] para seleccionar la columna

#Seleccionar 2 columnas con []
df_columnas = df_examen[['gender', 'math score']]
print(df_columnas)

print(type(df_columnas)) #El tipo de dato es DataFrame
# 1 corchete es Series y 2 corchetes es DataFrame

df_pruebas = df_examen[['gender', 'math score', 'reading score', 'writing score']]
print(df_pruebas)

#No podemos seleccionar 2 columnas con el atributo . ya que no es posible, por lo tanto debemos usar [] para seleccionar las columnas

#Agregar columna nueva
df_lengua = df_examen['lenguage score'] = 70
print(df_examen)

#Agregar una nueva columna con array
#El df tiene 1000 filas, por lo tanto debemos crear un array con 1000 elementos

array_nuevo = np.arange(0, 1000) #Crea un array con 1000 elementos
#Confirmar la cantidad de elementos del array
print(len(array_nuevo))

#Cambiando nombre de la columna
df_examen['lenguage score'] = array_nuevo
print(df_examen)

#Crear numeros aleatorios con numpy
array_aleatorio = np.random.randint(1, 101, size=1000) #Crea un array con 1000 elementos aleatorios entre 0 y 100

#Agregando un array como nueva columna al DataFrame
df_examen['lenguage score'] = array_aleatorio
print(df_examen)




