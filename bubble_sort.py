def bubble_sort(cabeza):
    cambio = True
    while cambio:
        cambio = False
        anterior = None
        actual = cabeza
        while actual and actual.siguiente:
            siguiente = actual.siguiente
            if actual.dato > siguiente.dato:
                actual.siguiente = siguiente.siguiente
                siguiente.siguiente = actual
                if anterior:
                    anterior.siguiente = siguiente
                else:
                    cabeza = siguiente
                anterior = siguiente
                cambio = True
            else:
                anterior = actual
                actual = actual.siguiente
    return cabeza
