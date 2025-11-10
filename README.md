# Laboratorio No. 12 - Programación Funcional con Python

**Curso:** Ingeniería en Ciencia de la Computación y Tecnologías de la Información  
**Universidad:** Universidad del Valle de Guatemala  
**Entrega:** Individual

## Descripción

Este repositorio contiene la solución completa del Laboratorio No. 12, que implementa operaciones funcionales usando **funciones lambda** en Python. Cada ejercicio está en un archivo independiente para facilitar su prueba y evaluación.

## Requisitos

- Python 3.7 o superior
- No se requieren librerías externas (solo Python estándar)

## Ejercicios

### Ejercicio 1: Ordenar lista de diccionarios
**Archivo:** `ejercicio1_ordenar_diccionarios.py`

Ordena una lista de diccionarios con respecto a una key especificada usando `sorted()` y lambda.

```python
# Ejemplo de uso
from ejercicio1_ordenar_diccionarios import ordenar_diccionarios_por_key

datos = [
    {'make': 'Nokia', 'model': 216, 'color': 'Black'},
    {'make': 'Apple', 'model': 2, 'color': 'Silver'},
    {'make': 'Huawei', 'model': 50, 'color': 'Gold'},
    {'make': 'Samsung', 'model': 7, 'color': 'Blue'}
]

resultado = ordenar_diccionarios_por_key(datos, 'model')

```

### Ejercicio 2: Potencia n-ésima de cada elemento
**Archivo:** `ejercicio2_potencia_nesima.py`

Calcula la potencia n-ésima de cada elemento de una lista usando `map` y `lambda`.

```python

# Ejemplo de uso
from ejercicio2_potencia_nesima import potencia_nesima_lista

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
resultado = potencia_nesima_lista(lista, 3)
# Resultado: [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]


```

### Ejercicio 3: Matriz transpuesta
**Archivo:** `ejercicio3_matriz_transpuesta.py`

Calcula la matriz transpuesta de una lista de listas usando `zip(*)` y `map`.

```python
# Ejemplo de uso
from ejercicio3_matriz_transpuesta import matriz_transpuesta

X = [[5, 1], [8, 0], [6, -1]]
XT = matriz_transpuesta(X)
# Resultado: [[5, 8, 6], [1, 0, -1]]

```

### Ejercicio 4: Eliminar elementos de una lista
**Archivo:** `ejercicio4_eliminar_elementos.py`

Elimina todos los elementos de `lista_original` que aparecen en `elementos_a_eliminar` usando `set` y `filter` con `lambda`.

```python
# Ejemplo de uso
from ejercicio4_eliminar_elementos import eliminar_elementos

lista_original = ['rojo', 'verde', 'azul', 'amarillo', 'gris', 'blanco', 'negro']
a_eliminar = ['amarillo', 'café', 'blanco']
resultado = eliminar_elementos(lista_original, a_eliminar)
# Resultado: ['rojo', 'verde', 'azul', 'gris', 'negro']
```