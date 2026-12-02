from bubble_sort import bubble_sort
from selection_sort import selection_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from utileria import leer_lista, mostrar_lista


ALGORITMOS = {
    "1": ("Bubble Sort", bubble_sort),
    "2": ("Selection Sort", selection_sort),
    "3": ("Insertion Sort", insertion_sort),
    "4": ("Merge Sort", merge_sort),
    "5": ("Quick Sort", quick_sort),
}


def menu():
    cabeza = None
    while True:
        print("\n1. Ingresar lista")
        print("2. Mostrar lista")
        print("3. Ordenar lista")
        print("4. Salir")
        opcion = input("Selecciona una opción: ").strip()
        match opcion:
            case "1":
                cabeza = leer_lista()
            case "2":
                mostrar_lista(cabeza)
            case "3":
                if cabeza is None:
                    print("Primero ingresa una lista.")
                    continue
                for clave, (nombre, _) in ALGORITMOS.items():
                    print(f"{clave}. {nombre}")
                algoritmo = input("Selecciona un algoritmo: ").strip()
                match ALGORITMOS.get(algoritmo):
                    case (nombre, funcion):
                        cabeza = funcion(cabeza)
                        print(f"Lista ordenada con {nombre}:")
                        mostrar_lista(cabeza)
                    case None:
                        print("Opción inválida.")
            case "4":
                print("Hasta luego.")
                break
            case _:
                print("Opción inválida.")


if __name__ == "__main__":
    menu()
