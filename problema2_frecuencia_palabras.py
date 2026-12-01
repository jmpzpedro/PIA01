"""PIA01 · Problema 2. Frecuencia de palabras en un texto.

Función que recibe una lista de palabras y la ruta de un fichero de texto y
devuelve un diccionario {palabra: nº de apariciones en el fichero}.
  1. Se eliminan los signos de puntuación y se pasa todo a minúsculas.
  2. Se usa un diccionario cuya clave es la palabra y su valor la frecuencia.
  3. Las palabras y sus frecuencias se muestran ordenadas por la palabra.
"""
import string
import sys
from pathlib import Path

# Además de la puntuación ASCII de string.punctuation, quitamos los signos
# propios del castellano y algunas comillas/guiones tipográficos.
SIGNOS = string.punctuation + "¿¡«»“”‘’—–…"
TABLA_SIN_SIGNOS = str.maketrans(SIGNOS, " " * len(SIGNOS))


def normalizar(texto):
    """Pasa el texto a minúsculas y sustituye los signos de puntuación por espacios."""
    return texto.lower().translate(TABLA_SIN_SIGNOS)


def frecuencia_palabras(palabras, ruta_fichero):
    """Cuenta cuántas veces aparece cada palabra de `palabras` en el fichero.

    Devuelve un diccionario ordenado alfabéticamente por la palabra. Las
    palabras buscadas también se normalizan, así que la búsqueda no distingue
    mayúsculas de minúsculas.
    """
    texto = Path(ruta_fichero).read_text(encoding="utf-8")
    tokens = normalizar(texto).split()

    # Diccionario clave = palabra buscada, valor = frecuencia (empieza en 0).
    buscadas = {normalizar(p).strip(): 0 for p in palabras}
    buscadas.pop("", None)
    for token in tokens:
        if token in buscadas:
            buscadas[token] += 1

    # Los diccionarios conservan el orden de inserción: los reconstruimos ordenados.
    return dict(sorted(buscadas.items()))


def mostrar_frecuencias(frecuencias):
    """Imprime las palabras y su frecuencia, ordenadas por la palabra."""
    ancho = max((len(p) for p in frecuencias), default=0)
    for palabra, veces in sorted(frecuencias.items()):
        print(f"  {palabra:<{ancho}} : {veces}")


if __name__ == "__main__":
    # Programa de prueba: por defecto usa texto_prueba.txt, que está junto al script.
    ruta = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("texto_prueba.txt")
    palabras = ["python", "datos", "inteligencia", "artificial", "modelo", "Aprendizaje", "java"]
    print(f"Fichero analizado: {Path(ruta).name}")
    print(f"Palabras buscadas: {palabras}\n")
    resultado = frecuencia_palabras(palabras, ruta)
    print("Frecuencias (ordenadas por palabra):")
    mostrar_frecuencias(resultado)
    print(f"\nDiccionario devuelto: {resultado}")
