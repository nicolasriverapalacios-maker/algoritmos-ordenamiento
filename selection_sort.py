def selection_sort(cabeza):
    ordenada = None
    ultimo = None
    while cabeza:
        anterior_menor = None
        menor = cabeza
        anterior = None
        actual = cabeza
        while actual:
            if actual.dato < menor.dato:
                anterior_menor = anterior
                menor = actual
            anterior = actual
            actual = actual.siguiente
        if anterior_menor:
            anterior_menor.siguiente = menor.siguiente
        else:
            cabeza = menor.siguiente
        menor.siguiente = None
        if ordenada is None:
            ordenada = menor
        else:
            ultimo.siguiente = menor
        ultimo = menor
    return ordenada
