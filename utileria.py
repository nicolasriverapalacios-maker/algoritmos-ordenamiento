from nodo import Nodo


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Ingresa un número entero válido.")


def leer_lista():
    while True:
        texto = input("Ingresa enteros separados por espacios: ").strip()
        if not texto:
            print("La lista no puede estar vacía.")
            continue
        cabeza = None
        ultimo = None
        try:
            for valor in texto.split():
                nodo = Nodo(int(valor))
                if cabeza is None:
                    cabeza = nodo
                else:
                    ultimo.siguiente = nodo
                ultimo = nodo
            return cabeza
        except ValueError:
            print("Todos los valores deben ser números enteros.")


def mostrar_lista(cabeza):
    if cabeza is None:
        print("La lista está vacía.")
        return
    actual = cabeza
    valores = []
    while actual:
        valores.append(str(actual.dato))
        actual = actual.siguiente
    print(" ".join(valores))
