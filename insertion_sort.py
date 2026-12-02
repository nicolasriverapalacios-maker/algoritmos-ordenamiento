def insertion_sort(cabeza):
    ordenada = None
    actual = cabeza
    while actual:
        siguiente = actual.siguiente
        if ordenada is None or actual.dato < ordenada.dato:
            actual.siguiente = ordenada
            ordenada = actual
        else:
            posicion = ordenada
            while posicion.siguiente and posicion.siguiente.dato <= actual.dato:
                posicion = posicion.siguiente
            actual.siguiente = posicion.siguiente
            posicion.siguiente = actual
        actual = siguiente
    return ordenada
