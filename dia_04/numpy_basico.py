import numpy as np
# Numpy suele ser más rápido que las listas de python y utilizan menos memoria

#  El ndarray de NumPy: un objeto de matriz multidimensional

data = np.array([[1,2,3], [3,4,5]])
print(data)

# Puedo realizar operaciones matemáticas
multiplicacion = data*2
print(multiplicacion)

# ndarray es un contenedor para datos homogéneos (del mismo tipo)
# Cada array tiene un shape y un type
print(data.shape)
print(data.dtype)

# Creando arrays
# La forma más sencilla es con la funcion ARRAY
numeros = [0,1,2,3,4,5,6]
array = np.array(numeros)
print(array)


numeros_2 = [[5,5,5],[6,6,6]]
array_2 = np.array(numeros_2)
print(array_2)

# Para saber cuantas dimensiones tiene un array usamos ndim
print(f"Este array tiene {array_2.ndim} dimensiones")

# Se pueden crear arrays con ceros, unos, vacios y en orden. Se pasa como una tupla
ceros = np.zeros((5,5))
unos = np.ones((3,3))
rango = np.arange(15)

print(ceros)
print(unos)
print(rango)


# Puedes convertir o transformar explícitamente una matriz de un tipo de datos a otro utilizando el método de ndarray astype
array_entero = np.array([1,2,3,4,5])    
array_flotante = array_entero.astype(np.float64)

print(array_flotante)

# Array de 3 dimensiones
array_3d = np.array([[1,2,3], [4,5,6], [7,8,9]])

#Para acceder a elementos del array
print(array_3d[1][1]) # Debería aparecer 5

arr3d = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

print(arr3d[0]) # Toma el primer array más pequeño: [1, 2, 3], [4, 5, 6]]
print(arr3d[1,0]) # Toma el primer el elemento del 2do array: [7,8,9]

# Los arrays se pueden segmentar con slide [1:4]

arr3d[:2, 2:] #La primer expresión invoca las filas, en ese ejemplo, la fila 0 y 1
            # Y el segundo parámetro invoca las columnas, es decir: que muestre la columna 2
            
# TRANSPOSICION DE MATRICES CON transpose
array = np.arange(15).reshape(3,5)
print(array)

print(array.T) #Cambia el array a (5,3)

# Transposicion de matices. Método dot
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
#Se multiplican posición por posición y después se suma todo:
""" 1·4 + 2·5 + 3·6
 4  + 10  + 18  = 32 """

print(np.dot(a, b))   # 32

# Paso 2. Transpuesta (T)
array_comun = np.array([[1, 2],
              [3, 4],
              [5, 6]]) # m tiene 3 filas y 2 columnas: Columna [1,3,5] y [2,4,6]
print(array_comun)
# m.T da vuelta la matriz, así que las columnas pasan a ser filas:

transpuesta = array_comun.T #Lo que eran columnas ahora son filas
print(transpuesta)
# [[1, 3, 5],    ← era la columna 0
#  [2, 4, 6]]    ← era la columna 1

# Paso 3 np.dot
print(np.dot(transpuesta, array_comun))
# [[35, 44],
#  [44, 56]]

# El resultado es de 2×2, porque m tiene 2 columnas. Cada casillero es el paso 1 aplicado a dos columnas de m
"""                  columna 0      columna 1
               ┌─────────────┬─────────────┐
   columna 0   │  col0·col0  │  col0·col1  │
               ├─────────────┼─────────────┤
   columna 1   │  col1·col0  │  col1·col1  │
               └─────────────┴─────────────┘ """

# El @ operador infijo es otra forma de realizar la multiplicación de matrices: 
# EJEMPLO: transpuesta @ array_comun

# Generación de numeros aleatorios
