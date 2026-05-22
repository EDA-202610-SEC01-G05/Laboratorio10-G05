def new_stack():
    """
    Crea una nueva pila vacía implementada sobre una linked list.
    Retorna un diccionario con size, first y last.
    """
    return {"size": 0, "first": None, "last": None}


def push(pila, element):
    """
    Agrega un elemento al tope de la pila (al final de la lista).
    """
    new_node = {"info": element, "next": None}

    if pila["size"] == 0:
        pila["first"] = new_node
        pila["last"] = new_node
    else:
        pila["last"]["next"] = new_node
        pila["last"] = new_node

    pila["size"] += 1
    return pila


def pop(pila):
    """
    Elimina y retorna el elemento en el tope de la pila.
    """
    if is_empty(pila):
        raise Exception("EmptyStructureError: stack is empty")

    if pila["size"] == 1:
        elemento = pila["last"]["info"]
        pila["first"] = None
        pila["last"] = None
        pila["size"] = 0
        return elemento

    current = pila["first"]
    while current["next"] != pila["last"]:
        current = current["next"]

    elemento = pila["last"]["info"]
    current["next"] = None
    pila["last"] = current
    pila["size"] -= 1
    return elemento


def is_empty(pila):
    """
    Retorna True si la pila está vacía.
    """
    return pila["size"] == 0


def top(pila):
    """
    Retorna el elemento en el tope de la pila sin eliminarlo.
    """
    if is_empty(pila):
        raise Exception("EmptyStructureError: stack is empty")
    return pila["last"]["info"]


def size(pila):
    """
    Retorna el número de elementos en la pila.
    """
    return pila["size"]
