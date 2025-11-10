# ejercicio2_potencia_nesima.py

def potencia_nesima_lista(lista, n):
    """
    Calcula la potencia n-ésima de cada elemento en una lista de enteros usando lambda.
    
    Args:
        lista: Lista de enteros
        n: Exponente positivo
    
    Returns:
        Lista con los elementos elevados a la potencia n
    """
    # Verificar que n sea un entero positivo
    if not isinstance(n, int) or n <= 0:
        raise ValueError("El exponente n debe ser un entero positivo")
    
    # Verificar que todos los elementos sean números
    if not all(isinstance(x, (int, float)) for x in lista):
        raise TypeError("Todos los elementos de la lista deben ser números")
    
    # Calcular potencia usando map y lambda
    return list(map(lambda x: x ** n, lista))


def mostrar_ejercicio2():
    print("\n" + "=" * 60)
    print("EJERCICIO 2: Potencia n-ésima de cada elemento")
    print("=" * 60)
    
    # Ejemplo del enunciado
    lista_original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    n = 3
    
    print(f"\nLista original: {lista_original}")
    print(f"Exponente n = {n}")
    
    resultado = potencia_nesima_lista(lista_original, n)
    print(f"Resultado (potencia {n}): {resultado}")
    
    # Casos adicionales de prueba
    print("\n--- Casos adicionales ---")
    
    # Potencia 2 (cuadrados)
    resultado_cuadrados = potencia_nesima_lista([1, 2, 3, 4, 5], 2)
    print(f"Cuadrados de [1, 2, 3, 4, 5]: {resultado_cuadrados}")
    
    # Potencia 1 (identidad)
    resultado_n1 = potencia_nesima_lista([10, 20, 30], 1)
    print(f"Potencia 1 de [10, 20, 30]: {resultado_n1}")
    
    # Potencia 4
    resultado_n4 = potencia_nesima_lista([2, 3], 4)
    print(f"Potencia 4 de [2, 3]: {resultado_n4}")


# Para ejecutar el ejercicio directamente
if __name__ == "__main__":
    mostrar_ejercicio2()