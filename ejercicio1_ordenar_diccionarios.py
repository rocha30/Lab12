# ejercicio1_ordenar_diccionarios.py

def ordenar_diccionarios_por_key(lista_diccionarios, key, reverse=False):
    """
    Ordena una lista de diccionarios con respecto a una key especificada usando lambda.
    
    Args:
        lista_diccionarios: Lista de diccionarios a ordenar
        key: La clave por la cual ordenar los diccionarios
        reverse: Si es True, ordena en orden descendente (opcional, default=False)
    
    Returns:
        Lista de diccionarios ordenada
    """
    # Verificar que la lista no esté vacía
    if not lista_diccionarios:
        return []
    
    # Verificar que todos los diccionarios tengan la key especificada
    if not all(key in dicc for dicc in lista_diccionarios):
        raise KeyError(f"Algunos diccionarios no contienen la key '{key}'")
    
    # Ordenar usando lambda para extraer el valor de la key
    return sorted(lista_diccionarios, key=lambda dicc: dicc[key], reverse=reverse)


# Función para mostrar resultados
def mostrar_ejercicio1():
    print("=" * 60)
    print("EJERCICIO 1: Ordenar lista de diccionarios")
    print("=" * 60)
    
    # Ejemplo del enunciado
    lista_original = [
        {'make': 'Nokia', 'model': 216, 'color': 'Black'},
        {'make': 'Apple', 'model': 2, 'color': 'Silver'},
        {'make': 'Huawei', 'model': 50, 'color': 'Gold'},
        {'make': 'Samsung', 'model': 7, 'color': 'Blue'}
    ]
    
    print("\nLista original:")
    for item in lista_original:
        print(f"  {item}")
    
    # Ordenar por modelo (ascendente)
    ordenada_asc = ordenar_diccionarios_por_key(lista_original, 'model')
    print("\nOrdenada por 'model' (ascendente):")
    for item in ordenada_asc:
        print(f"  {item}")
    
    # Ordenar por modelo (descendente)
    ordenada_desc = ordenar_diccionarios_por_key(lista_original, 'model', reverse=True)
    print("\nOrdenada por 'model' (descendente):")
    for item in ordenada_desc:
        print(f"  {item}")
    
    # Ordenar por marca
    ordenada_marca = ordenar_diccionarios_por_key(lista_original, 'make')
    print("\nOrdenada por 'make' (ascendente):")
    for item in ordenada_marca:
        print(f"  {item}")


# Para ejecutar el ejercicio directamente
if __name__ == "__main__":
    mostrar_ejercicio1()