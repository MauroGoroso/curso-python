# Día 3: Listas, tuplas, funciones y CSV

## Temas
- Comprensión de listas, simples y anidadas
- `lambda` y funciones pasadas como parámetro
- Desempaquetado de tuplas: `for equipo, d in tabla`
- Leer un CSV con `csv.DictReader` (la primera línea son los nombres de las columnas)
- Importar funciones de un archivo propio (`from futbol import ...`)
- `if __name__ == "__main__":` para que el código de prueba no se ejecute al importar
- Rutas con `Path(__file__).parent` para que funcionen desde cualquier carpeta

## Archivos
- `tuplas_y_funciones.py`: teoría y ejemplos
- `futbol.py`: módulo con las funciones para leer partidos y armar la tabla de posiciones
- `dia03_tabla_desde_csv.py`: script principal que usa `futbol.py`
- `data/partidos.csv`: datos de los partidos
