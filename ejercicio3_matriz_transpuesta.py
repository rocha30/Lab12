# ejercicio3_matriz_transpuesta.py

def matriz_transpuesta(matriz):
    """
    Calcula la transpuesta de una matriz (lista de listas) usando funciones lambda.
    
    Args:
        matriz: Lista de listas representando la matriz
    
    Returns:
        Lista de listas representando la matriz transpuesta
    """
    # Verificar que la matriz no esté vacía
    if not matriz or not matriz[0]:
        return []
    
    # Verificar que sea una matriz válida (todas las filas tienen igual longitud)
    longitud_fila = len(matriz[0])
    if not all(len(fila) == longitud_fila for fila in matriz):
        raise ValueError("La matriz no es válida: todas las filas deben tener la misma longitud")
    
    # Calcular transpuesta usando lambda y zip
    # zip(*matriz) descomprime la matriz en columnas
    # lambda para convertir cada columna (tupla) en lista
    return list(map(lambda columna: list(columna), zip(*matriz)))


def mostrar_ejercicio3():
    print("\n" + "=" * 60)
    print("EJERCICIO 3: Matriz transpuesta")
    print("=" * 60)
    
    # Ejemplo del enunciado
    X = [[5, 1], [8, 0], [6, -1]]
    
    print("\nMatriz original X:")
    for fila in X:
        print(f"  {fila}")
    
    transpuesta = matriz_transpuesta(X)
    print("\nMatriz transpuesta XT:")
    for fila in transpuesta:
        print(f"  {fila}")
    
    # Casos adicionales de prueba
    print("\n--- Casos adicionales ---")
    
    # Matriz cuadrada
    matriz_cuadrada = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"\nMatriz cuadrada:")
    for fila in matriz_cuadrada:
        print(f"  {fila}")
    print(f"Transpuesta:")
    for fila in matriz_transpuesta(matriz_cuadrada):
        print(f"  {fila}")
    
    # Matriz de 2x4
    matriz_2x4 = [[1, 2, 3, 4], [5, 6, 7, 8]]
    print(f"\nMatriz 2x4:")
    for fila in matriz_2x4:
        print(f"  {fila}")
    print(f"Transpuesta (4x2):")
    for fila in matriz_transpuesta(matriz_2x4):
        print(f"  {fila}")


# Para ejecutar el ejercicio directamente
if __name__ == "__main__":
    mostrar_ejercicio3()