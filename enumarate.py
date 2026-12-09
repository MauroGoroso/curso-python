#Como usar función enumerate() en Python
#La función enumerate() agrega un contador a un iterable y lo devuelve en forma de objeto enumerate. Este objeto se puede convertir en una lista de tuplas usando list().

seasons = ['Spring', 'Summer', 'Fall', 'Winter']
# Usando enumerate() para obtener el índice y el valor de cada elemento en la lista
for i, season in enumerate(seasons):
    print(f"Índice: {i}, Valor: {season}")