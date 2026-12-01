"""PIA01 · Problema 3. Trabajo con conjuntos.

Función que recibe dos listas de enteros y devuelve un diccionario con:
  1. La intersección (elementos comunes).
  2. La unión (todos los elementos, sin duplicados).
  3. La diferencia simétrica (elementos que están en una u otra, pero no en ambas).
Todas las operaciones se calculan con conjuntos (set), como exige el enunciado.
"""


def operaciones_conjuntos(lista1, lista2):
    """Calcula intersección, unión y diferencia simétrica de dos listas usando sets."""
    a = set(lista1)
    b = set(lista2)
    return {
        "interseccion": a & b,           # equivale a a.intersection(b)
        "union": a | b,                  # equivale a a.union(b)
        "diferencia_simetrica": a ^ b,   # equivale a a.symmetric_difference(b)
    }


def mostrar(resultado):
    """Muestra el diccionario con los conjuntos ordenados para que se lean mejor."""
    for clave, conjunto in resultado.items():
        print(f"  {clave:<21}: {sorted(conjunto)}")


if __name__ == "__main__":
    l1 = [1, 2, 3, 4, 5, 5, 6]
    l2 = [4, 5, 6, 7, 8, 8]
    print(f"Lista 1: {l1}")
    print(f"Lista 2: {l2}")
    res = operaciones_conjuntos(l1, l2)
    print("Resultado:")
    mostrar(res)
    print(f"\nDiccionario devuelto: {res}")
