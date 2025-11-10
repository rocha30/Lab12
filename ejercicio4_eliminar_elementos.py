# ejercicio4_eliminar_elementos.py

def eliminar_elementos(lista_original, elementos_a_eliminar):
    """
    Elimina elementos de una lista usando funciones lambda.
    
    Args:
        lista_original: Lista original
        elementos_a_eliminar: Lista con elementos a borrar
    
    Returns:
        Lista con los elementos remanentes
    """
    # Verificar que ambas sean listas
    if not isinstance(lista_original, list) or not isinstance(elementos_a_eliminar, list):
        raise TypeError("Ambos parámetros deben ser listas")
    
    # Crear un set para búsqueda eficiente (O(1))
    # Sin embargo, usaremos lambda para demostrar el concepto funcional
    elementos_set = set(elementos_a_eliminar)
    
    # Filtrar usando lambda
    # lambda x: x not in elementos_set retorna True si x NO está en elementos a eliminar
    return list(filter(lambda x: x not in elementos_set, lista_original))


def mostrar_ejercicio4():
    print("\n" + "=" * 60)
    print("EJERCICIO 4: Eliminar elementos de una lista")
    print("=" * 60)
    
    # Ejemplo del enunciado
    lista_original = ['rojo', 'verde', 'azul', 'amarillo', 'gris', 'blanco', 'negro']
    elementos_a_borrar = ['amarillo', 'café', 'blanco']
    
    print(f"\nLista original: {lista_original}")
    print(f"Elementos a eliminar: {elementos_a_borrar}")
    
    resultado = eliminar_elementos(lista_original, elementos_a_borrar)
    print(f"Resultado: {resultado}")
    
    # Casos adicionales de prueba
    print("\n--- Casos adicionales ---")
    
    # Eliminar números de una lista
    lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    eliminar_numeros = [2, 4, 6, 8, 10]
    print(f"\nLista de números: {lista_numeros}")
    print(f"Eliminar: {eliminar_numeros}")
    print(f"Resultado: {eliminar_elementos(lista_numeros, eliminar_numeros)}")
    
    # Lista vacía de elementos a eliminar
    print(f"\nSin elementos a eliminar:")
    print(f"Resultado: {eliminar_elementos(lista_numeros, [])}")
    
    # Lista original vacía
    print(f"\nLista original vacía:")
    print(f"Resultado: {eliminar_elementos([], eliminar_numeros)}")


# Para ejecutar el ejercicio directamente
if __name__ == "__main__":
    mostrar_ejercicio4()