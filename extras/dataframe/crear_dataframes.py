import pandas as pd
import numpy as np

#Crear Dataframes usando Arrays

#Creando array
data = np.array([[1,3], [2,5], [3,7]])
print(data) 

#Crear array en forma de lista
data1 = [[1,3], [2,5], [3,7]]

#Es exactamente lo mismo que el anterior, pero en forma de lista


#Creando un dataframe
dataframe = pd.DataFrame(data, columns=['Columna 1', 'Columna 2'], index=['Fila A', 'Fila B', 'Fila C'])
print(dataframe)

#Creando un DataFrame usando diccionarios
paises = ["Colombia", "México", "Perú"]
poblacion = [1000, 2000, 3000]

#Almacenando listas en diccionario
datos = {'País': paises, 'Población': poblacion}

#Creando el dataframe
df_paises = pd.DataFrame(datos)
#Mostrando dataframe
print(df_paises)


#Creando dataframe con archivo CSV
#Leyendo archivo CSV
df_csv = pd.read_csv("C:\\Users\\Mauro Goroso\\Downloads\\StudentsPerformance.csv")
print(df_csv)

