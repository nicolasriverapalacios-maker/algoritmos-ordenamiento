def merge_sort(cabeza):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza
    izquierda, derecha = dividir(cabeza)
    izquierda = merge_sort(izquierda)
    derecha = merge_sort(derecha)
    return combinar(izquierda, derecha)


def dividir(cabeza):
    lento = cabeza
    rapido = cabeza.siguiente
    while rapido and rapido.siguiente:
        lento = lento.siguiente
        rapido = rapido.siguiente.siguiente
    derecha = lento.siguiente
    lento.siguiente = None
    return cabeza, derecha


def combinar(izquierda, derecha):
    inicio = None
    ultimo = None
    while izquierda or derecha:
        if derecha is None or (izquierda is not None and izquierda.dato <= derecha.dato):
            nodo = izquierda
            izquierda = izquierda.siguiente
        else:
            nodo = derecha
            derecha = derecha.siguiente
        nodo.siguiente = None
        if inicio is None:
            inicio = nodo
        else:
            ultimo.siguiente = nodo
        ultimo = nodo
    return inicio
