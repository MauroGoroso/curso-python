#Como hacer para filtrar elementos de una lista en Python
# Ej: Nombres que tienen más de una letra "a"

nombres = ["Susana", "Mauro", "Juan", "María"]

nombres_con_dos_a = []

for nombre in nombres:
    if nombre.count("a") >= 2:
        nombres_con_dos_a.append(nombre)
        print(nombre)
        
print(nombres_con_dos_a)