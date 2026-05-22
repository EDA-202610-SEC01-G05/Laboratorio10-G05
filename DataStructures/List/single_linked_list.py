def new_list():
    newlist = {
        "first": None,
        "last": None,
        "size": 0,
    }
    return newlist

def get_element(my_list, pos):
    searchpos = 0
    node = my_list["first"]
    while searchpos < pos:
        node = node["next"]
        searchpos += 1
    return node["info"]

def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]
    count = 0
    while not is_in_array and temp is not None:
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp = temp["next"]
            count += 1

    if not is_in_array:
        count = -1
    return count


def is_empty(my_list):
    return my_list['size'] == 0

def add_first(my_list, element):

    new_node = {'info': element, 'next': my_list['first']}

    if my_list['size'] == 0:
        my_list['last'] = new_node

    my_list['first'] = new_node
    my_list['size'] += 1

    return my_list

def add_last(my_list, element):

    new_node = {'info': element, 'next': None}

    if my_list['size'] == 0:
        my_list['first'] = new_node
    else:
        my_list['last']['next'] = new_node

    my_list['last'] = new_node
    my_list['size'] += 1

    return my_list

def size(my_list):

     return my_list['size']

def firs_element(my_list):

    if my_list["first"] is None:
        return None
    return my_list["first"]["info"]

def last_element(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    return my_list['last']['info']


def delete_element(my_list, pos):
    if pos < 0 or pos >= my_list['size']:
        raise Exception('IndexError: list index out of range')

    if pos == 0:
        my_list['first'] = my_list['first']['next']
        if my_list['size'] == 1:
            my_list['last'] = None
    else:
        prev = my_list['first']
        for _ in range(pos - 1):
            prev = prev['next']
        node_to_delete = prev['next']
        prev['next'] = node_to_delete['next']
        if pos == my_list['size'] - 1:
            my_list['last'] = prev

    my_list['size'] -= 1
    return my_list

def remove_first(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"

    element = my_list['first']['info']
    my_list['first'] = my_list['first']['next']
    my_list['size'] -= 1

    if my_list['size'] == 0:
        my_list['last'] = None

    return element


def remove_last(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"

    if my_list['size'] == 1:
        element = my_list['first']['info']
        my_list['first'] = None
        my_list['last'] = None
        my_list['size'] = 0
        return element

    prev = None
    current = my_list['first']
    while current['next'] is not None:
        prev = current
        current = current['next']

    prev['next'] = None
    my_list['last'] = prev
    my_list['size'] -= 1

    return current['info']


def insert_element(my_list, element, pos):
    if pos < 0 or pos > my_list['size']:
        return "IndexError: list index out of range"

    if pos == 0:
        return add_first(my_list, element)
    if pos == my_list['size']:
        return add_last(my_list, element)

    new_node = {'info': element, 'next': None}
    prev = None
    current = my_list['first']
    count = 0
    while count < pos:
        prev = current
        current = current['next']
        count += 1

    new_node['next'] = current
    prev['next'] = new_node
    my_list['size'] += 1
    return my_list


def change_info(my_list, pos, new_info):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"

    current = my_list['first']
    count = 0
    while count < pos:
        current = current['next']
        count += 1

    current['info'] = new_info
    return my_list


def exchange(my_list, pos1, pos2):
    if (pos1 < 0 or pos1 >= my_list['size'] or
        pos2 < 0 or pos2 >= my_list['size']):
        return "IndexError: list index out of range"

    if pos1 == pos2:
        return my_list

    current1 = my_list['first']
    count1 = 0
    while count1 < pos1:
        current1 = current1['next']
        count1 += 1

    current2 = my_list['first']
    count2 = 0
    while count2 < pos2:
        current2 = current2['next']
        count2 += 1

    current1['info'], current2['info'] = current2['info'], current1['info']
    return my_list


def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"

    newlist = new_list()
    current = my_list['first']
    count = 0
    while count < pos:
        current = current['next']
        count += 1

    sub_count = 0
    while current is not None and sub_count < num_elements:
        add_last(newlist, current['info'])
        current = current['next']
        sub_count += 1

    return newlist




#Basado en notas de las presentaciones de la clase
def merge_sort(my_list, sort_criteria):
    """
    Genera una copia auxiliar de la lista a ordenar para poner los elementos ordenados ahí.
    Args:
        lst: lista a ordenar
        sort_criteria: función que compara los elementos bajo un orden total.
    """
    if my_list["size"] <= 1:
        return my_list

    first_node = my_list["first"]
    node = my_list["first"]
    prev_node = None

    # Encontrar el nodo medio
    while node is not None and node["next"] is not None:
        prev_node = first_node
        first_node = first_node["next"]
        node = node["next"]["next"]

    # Crear segunda mitad (right_half)
    right_half = new_list()
    right_half["first"] = first_node
    right_half["last"] = my_list["last"]
    right_half["size"] = my_list["size"] // 2


    # Cortar la primera mitad (left_half) en el nodo anterior al medio
    left_half = new_list()
    if prev_node is not None:
        prev_node["next"] = None  # ← IMPORTANTE: cortar el next
    left_half["last"] = prev_node
    left_half["size"] = my_list["size"] - right_half["size"]

    left_sorted = merge_sort(left_half, sort_criteria)
    right_sorted = merge_sort(right_half, sort_criteria)

    return merge_lists(left_sorted, right_sorted, sort_criteria)

def merge_lists(left, right, sort_crit):
    """
    Mezclar dos listas ordenadas reorganizando PUNTEROS NEXT



    """
    result = new_list()
    current_result = None
    current_left = left["first"]
    current_right = right["first"]

    # Mezclar mientras ambas listas tengan elementos
    while current_left is not None and current_right is not None:
        if sort_crit(current_left["info"], current_right["info"]):
            if result["first"] is None:
                result["first"] = current_left
                current_result = current_left
            else:
                current_result["next"] = current_left  # ← ACTUALIZAR NEXT
                current_result = current_result["next"]
            current_left = current_left["next"]
        else:
            if result["first"] is None:
                result["first"] = current_right
                current_result = current_right
            else:
                current_result["next"] = current_right  # ← ACTUALIZAR NEXT
                current_result = current_result["next"]
            current_right = current_right["next"]

    # Agregar los elementos restantes de left
    if current_left is not None:
        if current_result is None:
            result["first"] = current_left
        else:
            current_result["next"] = current_left  # ← ACTUALIZAR NEXT
        result["last"] = left["last"]

    # Agregar los elementos restantes de right
    if current_right is not None:
        if current_result is None:
            result["first"] = current_right
        else:
            current_result["next"] = current_right  # ← ACTUALIZAR NEXT
        result["last"] = right["last"]

    # Actualizar el último nodo si es necesario
    if result["last"] is None:
        # Encontrar el último nodo
        last_node = result["first"]
        while last_node is not None and last_node["next"] is not None:
            last_node = last_node["next"]
        result["last"] = last_node

    result["size"] = left["size"] + right["size"]
    return result

def default_sort_criteria(element_1, element_2):

    if isinstance(element_1, dict) and isinstance(element_2, dict):
        return float(element_1.get("average_rating", 0)) < float(element_2.get("average_rating", 0))
    return element_1 < element_2

def get_node_at(my_list, pos):
    """Devuelve el nodo en la posición 'pos' (0-based)."""
    current = my_list["first"]
    index = 0
    while current and index < pos:
        current = current["next"]
        index += 1
    return current

def swap_nodes(node1, node2):
    """Intercambia los valores de dos nodos."""
    node1["info"], node2["info"] = node2["info"], node1["info"]

def shell_sort(my_list, sort_crit):
    """Ordena la lista enlazada usando Shell Sort."""
    n = my_list["size"]
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp_node = get_node_at(my_list, i)
            j = i

            while j >= gap and sort_crit(get_node_at(my_list, j - gap)["info"], temp_node["info"]) > 0:
                swap_nodes(get_node_at(my_list, j), get_node_at(my_list, j - gap))
                j -= gap

        gap //= 2

    return my_list
def selection_sort(my_list, sort_crit):
    if my_list['size'] <= 1:
        return my_list

    current = my_list['first']

    while current is not None:
        min_node = current
        next_node = current['next']

        while next_node is not None:
            if sort_crit(next_node['info'], min_node['info']):
                min_node = next_node
            next_node = next_node['next']

        if min_node != current:
            current_data = current['info']
            current['info'] = min_node['info']
            min_node['info'] = current_data

        current = current['next']

    return my_list

def default_sort_criteria(a, b):
    return a < b

def first_element(my_list):
    if my_list["first"] is None:
        return None
    return my_list["first"]["info"]

def unir(list1, list2, sort_crit=default_sort_criteria):
    merged_list = new_list()

    current = list1['first']
    while current is not None:
        add_last(merged_list, current['info'])
        current = current['next']

    current = list2['first']
    while current is not None:
        add_last(merged_list, current['info'])
        current = current['next']

    return merged_list

def quick_sort(my_list, sort_crit=default_sort_criteria):
    if my_list['size'] <= 1:
        return my_list

    pivot = first_element(my_list)
    left_list = new_list()
    right_list = new_list()
    middle_list = new_list()

    current = my_list["first"]
    while current is not None:
        if sort_crit(current['info'], pivot) and current['info'] != pivot:
            add_last(left_list, current['info'])
        elif current['info'] == pivot:
            add_last(middle_list, current['info'])
        else:
            add_last(right_list, current['info'])
        current = current['next']

    left_sorted = quick_sort(left_list, sort_crit)
    right_sorted = quick_sort(right_list, sort_crit)

    lista_unida = unir(left_sorted, middle_list, sort_crit)
    lista_unida = unir(lista_unida, right_sorted, sort_crit)

    return lista_unida

def insertion_sort(my_list, sort_crit):
    size = my_list['size']

    if size <= 1:
        return my_list

    # Caso especial para 2 elementos
    if size == 2:
        first = my_list['first']
        second = first['next']
        if not sort_crit(first['info'], second['info']):
            # Intercambiar
            first['next'] = None
            second['next'] = first
            my_list['first'] = second
            my_list['last'] = first
        return my_list

    # Para listas de más de 2 elementos
    if size > 2:
        # Usar un nodo centinela temporal para simplificar
        sentinel = {'info': None, 'next': my_list['first']}
        current = my_list['first']['next']  # Empezar desde el segundo nodo
        prev = my_list['first']  # Nodo anterior a current

        while current is not None:
            next_node = current['next']  # Guardar el siguiente nodo

            if not sort_crit(prev['info'], current['info']):
                search_prev = sentinel
                search_current = sentinel['next']

                while search_current != current and sort_crit(search_current['info'], current['info']):
                    search_prev = search_current
                    search_current = search_current['next']

                # Si hay que mover el nodo actual
                if search_current != current:
                    # Desconectar el nodo actual de su posición actual
                    prev['next'] = current['next']

                    # Insertar el nodo actual en la posición correcta
                    search_prev['next'] = current
                    current['next'] = search_current

                    # Actualizar last
                    if current['next'] is None:
                        my_list['last'] = current
                    if prev['next'] is None:
                        my_list['last'] = prev

                current = prev['next']
            else:
                prev = current
                current = next_node

        my_list['first'] = sentinel['next']

        # Asegurar que last esté correcto
        if my_list['first'] is None:
            my_list['last'] = None
        else:
            temp = my_list['first']
            while temp['next'] is not None:
                temp = temp['next']
            my_list['last'] = temp

    return my_list