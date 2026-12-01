"""PIA01 · Problema 1. Procesamiento de una lista de enteros.

Función que recibe una lista de enteros y devuelve otra en la que:
  1. Se han eliminado los números negativos.
  2. Se han eliminado los repetidos (quedándonos con uno de cada).
  3. Los números quedan ordenados de menor a mayor.
"""


def procesar_lista(numeros):
    """Devuelve los enteros no negativos de `numeros`, sin repetidos y ordenados.

    >>> procesar_lista([4, -1, 2, 4, 3, -5, 2])
    [2, 3, 4]
    """
    # 1) Filtramos los negativos (el 0 no es negativo, así que se conserva).
    no_negativos = [n for n in numeros if n >= 0]
    # 2) Un conjunto (set) no admite elementos repetidos: así nos quedamos con uno de cada.
    sin_repetidos = set(no_negativos)
    # 3) sorted() devuelve una lista nueva ordenada de menor a mayor.
    return sorted(sin_repetidos)


if __name__ == "__main__":
    ejemplos = [
        [4, -1, 2, 4, 3, -5, 2],   # ejemplo del enunciado -> [2, 3, 4]
        [10, 0, -3, 7, 7, 0, 1],
        [-1, -2, -3],              # todos negativos -> lista vacía
        [],                        # lista vacía -> lista vacía
    ]
    for lista in ejemplos:
        print(f"Entrada: {lista}  ->  Salida: {procesar_lista(lista)}")
