def quick_sort(cabeza):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza
    pivote = cabeza.dato
    menores = iguales = mayores = None
    menor_ultimo = igual_ultimo = mayor_ultimo = None
    actual = cabeza
    while actual:
        siguiente = actual.siguiente
        actual.siguiente = None
        if actual.dato < pivote:
            menores, menor_ultimo = agregar(menores, menor_ultimo, actual)
        elif actual.dato > pivote:
            mayores, mayor_ultimo = agregar(mayores, mayor_ultimo, actual)
        else:
            iguales, igual_ultimo = agregar(iguales, igual_ultimo, actual)
        actual = siguiente
    menores = quick_sort(menores)
    mayores = quick_sort(mayores)
    return unir(unir(menores, iguales), mayores)


def agregar(cabeza, ultimo, nodo):
    if cabeza is None:
        return nodo, nodo
    ultimo.siguiente = nodo
    return cabeza, nodo


def unir(izquierda, derecha):
    if izquierda is None:
        return derecha
    actual = izquierda
    while actual.siguiente:
        actual = actual.siguiente
    actual.siguiente = derecha
    return izquierda
