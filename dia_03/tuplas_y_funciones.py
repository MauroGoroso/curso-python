#Tupla
#Una tupla es una secuencia inmutable y de longitud fija

tupla = (4,5)
print(tupla)

# Puedes convertir cualquier secuencia o iterador en una tupla invocando tuple:
numeros = [1,2,4]

print(tuple(numeros))
print(type(tuple(numeros)))

palabras = "Hola mi brooo"
print(tuple(palabras))
print(type(tuple(palabras)))

# Se puede acceder a los elementos mediante corchetes
print(tupla[1])

# Desempaquetada de tuplas
tupla_empaquetada = (7,8,9)
siete, ocho, nueve = tupla_empaquetada

print(siete, ocho, nueve)

# Funciones integradas
# Enumerate (agrega indice a una iteracion)
numeros = [10,20,26,43,54,15]

for i, num in enumerate(numeros):
    print(f"{i+1}: {num}")

# Sort: Para ordenar secuencias

# Zip: “empareja” los elementos de varias listas, tuplas u otras secuencias para crear una lista de tuplas:

secuencia_1 = ["uno", "dos", "tres"]
secuencia_2 = [1,2,3]

secuencia_final = zip(secuencia_1, secuencia_2)
print(list(secuencia_final))

# Un uso común zip es iterar simultáneamente sobre múltiples secuencias, posiblemente también combinado con enumerate:
for i, (a,b) in enumerate(zip(secuencia_1, secuencia_2)):
    print(f"{i}: {a}, {b}")
    
# Comprensión de listas
# Su forma básica es la siguiente:
# [expr for value in collection if condition]

# La condición de filtro puede omitirse, dejando solo la expresión. Por ejemplo, dada una lista de cadenas, podríamos filtrar las cadenas con una longitud igual 2o menor y convertirlas a mayúsculas de esta manera:

palabras = ["a", "los", "Cliente", "Sumar", "bc"]

[palabra.upper() for palabra in palabras if len(palabra) >= 3]

print([palabra.upper() for palabra in palabras if len(palabra) >= 3])

# COMPRENSIÓN DE LISTAS ANIDADAS
nombres_total = [["John", "Emily", "Michael", "Mary", "Steven"],
             ["Maria", "Juan", "Javier", "Natalia", "Pilar"]]

#Queremos filtrar una busqueda que como resultado dé solo los nombres con más de 2 "a"

resultado = []

for x in nombres_total:
    nombres_con_a = [nombre for nombre in x if nombre.count("a") >= 2]
    resultado.append(nombres_con_a)

print(resultado)

# Aplanando tuplas
las_tuplas = [(1,2,3),(4,5,6),(7,8,9)]

aplanadas = [x for tupla in las_tuplas for x in tupla] #Es como si fuera un for anindado
# x for tupla in tupla toma las tuplas (1,2,3), (4,5,6)....
# for x in tupla toma cada número de la tupla formando una sola lista
print(aplanadas)


# FUNCIONES
# Declarando la función
def suma(a,b):
    return a+b
# Obteniendo el resultado
resultado = suma(1,4)
print(resultado)

#Una función puede devolver diferentes valores. Tanto con tuplas o en formato dict{"a": a}
def f():
    a = 5
    b = 6
    c = 7
    return a, b, c
valor_retornado = f()
print(valor_retornado)

# LAS FUNCIONES SON OBJETOS
# Funciones Lambda

def funcion_normal(x):
    return x * 2

funcion_equivalente = lambda x: x*2


lista = [2,4,6,8]
def queseyo(lista, f):
    return [f(x) for x in lista]

queseyo(lista, lambda x : x * 2)
