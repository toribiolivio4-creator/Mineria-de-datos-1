"""
Sistema de Recomendación de Libros
-----------------------------------
Permite agregar libros, buscarlos por género y recibir una recomendación
basada en la puntuación (popularidad) dentro de un género de interés.
"""

import csv
import os


class Libro:
    """Representa un libro con título, autor, género y puntuación."""

    def __init__(self, titulo, autor, genero, puntuacion):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.puntuacion = puntuacion

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.genero}) | Puntuación: {self.puntuacion}"


# Lista donde se almacenan todos los objetos Libro
lista_libros = []


def cargar_libros_iniciales():
    """Carga los 10 libros de ejemplo provistos en la consigna."""
    datos_iniciales = [
        ("Cien años de soledad", "Gabriel García Márquez", "Ficción", 4.5),
        ("1984", "George Orwell", "Ciencia Ficción", 4.3),
        ("El Hobbit", "J.R.R. Tolkien", "Fantasía", 4.7),
        ("Orgullo y Prejuicio", "Jane Austen", "Romance", 4.2),
        ("Crimen y Castigo", "Fiódor Dostoyevski", "Clásico", 4.4),
        ("Los Juegos del Hambre", "Suzanne Collins", "Juvenil", 4.1),
        ("Don Quijote de la Mancha", "Miguel de Cervantes", "Clásico", 4.6),
        ("Harry Potter y la Piedra Filosofal", "J.K. Rowling", "Fantasía", 4.8),
        ("Los Pilares de la Tierra", "Ken Follett", "Histórica", 4.4),
        ("Cazadores de Sombras: Ciudad de Hueso", "Cassandra Clare", "Fantasía", 4.0),
    ]
    for titulo, autor, genero, puntuacion in datos_iniciales:
        lista_libros.append(Libro(titulo, autor, genero, puntuacion))


def cargar_libros_desde_csv(ruta_archivo):
    """
    Lee un archivo CSV con columnas: titulo, autor, genero, puntuacion
    y agrega cada fila como un objeto Libro a lista_libros.
    """
    if not os.path.exists(ruta_archivo):
        print(f"⚠ No se encontró el archivo '{ruta_archivo}'.")
        return

    try:
        with open(ruta_archivo, newline="", encoding="utf-8") as archivo_csv:
            lector = csv.DictReader(archivo_csv)
            contador = 0
            for fila in lector:
                try:
                    titulo = fila["titulo"].strip()
                    autor = fila["autor"].strip()
                    genero = fila["genero"].strip()
                    puntuacion = float(fila["puntuacion"])
                    lista_libros.append(Libro(titulo, autor, genero, puntuacion))
                    contador += 1
                except (KeyError, ValueError):
                    print(f"⚠ Fila inválida, se omite: {fila}")
            print(f"✔ Se cargaron {contador} libro(s) desde '{ruta_archivo}'.")
    except Exception as error:
        print(f"⚠ Error al leer el archivo CSV: {error}")


def agregar_libro():
    """Solicita datos al usuario y agrega un nuevo Libro a la lista."""
    print("\n--- Agregar nuevo libro ---")
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Género: ").strip()

    while True:
        entrada_puntuacion = input("Puntuación (0.0 - 5.0): ").strip()
        try:
            puntuacion = float(entrada_puntuacion)
            break
        except ValueError:
            print("Por favor ingresá un número válido (ej: 4.5).")

    nuevo_libro = Libro(titulo, autor, genero, puntuacion)
    lista_libros.append(nuevo_libro)
    print(f"✔ Libro '{titulo}' agregado correctamente.")


def buscar_libros_por_genero():
    """Muestra los títulos de los libros que pertenecen a un género dado."""
    print("\n--- Buscar libros por género ---")
    genero_buscado = input("Ingresá el género a buscar: ").strip()

    encontrados = [
        libro for libro in lista_libros
        if libro.genero.lower() == genero_buscado.lower()
    ]

    if encontrados:
        print(f"\nLibros encontrados en el género '{genero_buscado}':")
        for libro in encontrados:
            print(f"  - {libro.titulo} ({libro.autor})")
    else:
        print(f"No se encontraron libros en el género '{genero_buscado}'.")


def recomendar_libro():
    """Recomienda el libro con mayor puntuación dentro de un género dado."""
    print("\n--- Recomendación de libro ---")
    genero_interes = input("¿Qué género te interesa? ").strip()

    candidatos = [
        libro for libro in lista_libros
        if libro.genero.lower() == genero_interes.lower()
    ]

    if not candidatos:
        print(f"No hay libros disponibles en el género '{genero_interes}'.")
        return

    mejor_libro = max(candidatos, key=lambda libro: libro.puntuacion)
    print(f"\n📚 Te recomendamos: '{mejor_libro.titulo}' de {mejor_libro.autor}")
    print(f"   Género: {mejor_libro.genero} | Puntuación: {mejor_libro.puntuacion}")


def mostrar_menu():
    print("\n===== SISTEMA DE RECOMENDACIÓN DE LIBROS =====")
    print("1. Agregar libro")
    print("2. Buscar libros por género")
    print("3. Recomendar libro")
    print("4. Cargar libros desde archivo CSV")
    print("5. Ver todos los libros cargados")
    print("6. Salir")


def ver_todos_los_libros():
    print("\n--- Todos los libros cargados ---")
    if not lista_libros:
        print("No hay libros cargados todavía.")
        return
    for libro in lista_libros:
        print(f"  - {libro}")


def main():
    cargar_libros_iniciales()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción (1-6): ").strip()

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            buscar_libros_por_genero()
        elif opcion == "3":
            recomendar_libro()
        elif opcion == "4":
            ruta = input("Ruta del archivo CSV (ej: libros.csv): ").strip()
            cargar_libros_desde_csv(ruta)
        elif opcion == "5":
            ver_todos_los_libros()
        elif opcion == "6":
            print("¡Gracias por usar el sistema de recomendación de libros! 👋")
            break
        else:
            print("Opción inválida. Por favor elegí un número del 1 al 6.")


if __name__ == "__main__":
    main()