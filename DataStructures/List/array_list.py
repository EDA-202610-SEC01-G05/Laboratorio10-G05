from datetime import datetime

def new_list():
    newlist = {
        'elements': [],
        'size': 0,
    }
    return newlist

lista = new_list()

# Agregamos algunos elementos con fechas en formato string
lista['elements'].append({'id': 1, 'fecha': '2015-01-20 12:45:00'})
lista['elements'].append({'id': 2, 'fecha': '2015-01-21 09:30:00'})
lista['elements'].append({'id': 3, 'fecha': '2015-01-20 18:15:00'})
lista['size'] = len(lista['elements'])

# Convertimos las fechas a objetos datetime
for elem in lista['elements']:
    elem['fecha'] = datetime.strptime(elem['fecha'], "%Y-%m-%d %H:%M:%S")

print(lista)


def get_element(my_list, index):
    return my_list["elements"][index]

def is_present(my_list, element, cmp_function):

    size = my_list["size"]
    if size > 0:
        keyexist = False
        for keypos in range(0, size):
            info = my_list["elements"][keypos]
            if cmp_function(element, info) == 0:
                keyexist = True
                break
        if keyexist:
            return keypos
    return -1

def is_empty(my_list):
    return my_list['size'] == 0


def add_first(my_list, element):

     my_list['elements'] = [element] + my_list['elements']
     my_list['size'] += 1
     return my_list


def add_last(my_list, element):

     my_list['elements'].append(element)
     my_list['size'] += 1
     return my_list


def size(my_list):

     return my_list['size']


def first_element(my_list):

    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    return my_list['elements'][0]
#Prueba interna
#
#   lista= {'elements': [7, 2, 3], 'size': 3}
#   y = first_element(lista)
#   print(y)

def last_element(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    return my_list['elements'][-1]


def get_element(my_list, pos):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"
    return my_list['elements'][pos]


def delete_element(my_list, pos):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"
    my_list['elements'].pop(pos)
    my_list['size'] -= 1
    return my_list


def remove_first(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    element = my_list['elements'].pop(0)
    my_list['size'] -= 1
    return element


def remove_last(my_list):
    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    element = my_list['elements'].pop()
    my_list['size'] -= 1
    return element


def insert_element(my_list, element, pos):
    if pos < 0 or pos > my_list['size']:
        return "IndexError: list index out of range"
    my_list['elements'].insert(pos, element)
    my_list['size'] += 1
    return my_list


def change_info(my_list, pos, new_info):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"
    my_list['elements'][pos] = new_info
    return my_list


def exchange(my_list, pos1, pos2):
    if (pos1 < 0 or pos1 >= my_list['size'] or
        pos2 < 0 or pos2 >= my_list['size']):
        return "IndexError: list index out of range"
    my_list['elements'][pos1], my_list['elements'][pos2] = \
        my_list['elements'][pos2], my_list['elements'][pos1]
    return my_list


def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"
    end = pos + num_elements
    newlist = {
        'elements': my_list['elements'][pos:end],
        'size': len(my_list['elements'][pos:end])
    }
    return newlist




def insertion_sort(my_list, sort_crit):
    elements = my_list['elements']
    size = my_list['size']
    #Solo hace el ordenamiento si el tamaño es mayor a 1
    if size != 0 and size != 1:
        for i in range(1, size):
            current = elements[i] #evaluo cada elemento de la lista
            j = i - 1 #el valor anterior al evaluado
            while j >= 0 and sort_crit(elements[j], current): #while para no hacer recorridos innecesarios
                elements[j + 1] = elements[j] #swap
                j -= 1
            elements[j + 1] = current #swap
    return my_list

def selection_sort(my_list, sort_crit):
    n = my_list["size"]
    elements = my_list["elements"]
    for i in range(n-1):
        min_index = i
        for j in range(i + 1,n):
            if sort_crit(elements[j], elements[min_index]):
                min_index = j

        elements[i], elements[min_index] = elements[min_index], elements[i]

    return my_list

def default_sort_criteria(a, b):
    return a < b

def unir(list1, list2, sort_crit=default_sort_criteria):
    merged_list = new_list()

    for elem in list1['elements']:
        add_last(merged_list, elem)
    for elem in list2['elements']:
        add_last(merged_list, elem)

    return merged_list

def quick_sort(my_list, sort_crit=default_sort_criteria):
    """
    Ordena un ArrayList usando QuickSort.
    """
    if my_list['size'] <= 1:
        return my_list

    pivot = first_element(my_list)
    left_list = new_list()
    right_list = new_list()
    middle_list = new_list()

    for elem in my_list['elements']:
        if sort_crit(elem, pivot) and elem != pivot:
            add_last(left_list, elem)
        elif elem == pivot:
            add_last(middle_list, elem)
        else:
            add_last(right_list, elem)

    left_sorted = quick_sort(left_list, sort_crit)
    right_sorted = quick_sort(right_list, sort_crit)

    lista_unida = unir(left_sorted, middle_list, sort_crit)
    lista_unida = unir(lista_unida, right_sorted, sort_crit)

    return lista_unida
            

#Basado en notas de las presentaciones de la clase
def merge_sort(my_list, sort_criteria):
    """
    Genera una copia auxiliar de la lista a ordenar para poner los elementos ordenados ahí.
    Args:
        lst: lista a ordenar
        sort_criteria: función que compara los elementos bajo un orden total.
    """
    size = len(my_list)
    if size > 1:
        aux_list = sub_list(my_list, 0, size) # crear una lista idéntica a la lista original
        merge_sort_recursive(my_list, aux_list, sort_criteria, 0, size-1)
    return my_list

def merge_sort_recursive(lst, aux_list, sort_crit, lo, hi):
    """
    Función recursiva de ordenamiento por merge de una lista.
    Args:
        lst: lista a ordenar
        aux_lst: lista auxiliar del mismo tamaño de la original para facilitar la mezcla
        sort_crit: función tal que compara los elementos bajo un orden total.
        lo: posición del primer elemento en el rango de elementos a ordenar
        hi: posición del ultimo elemento en el rango de elementos a ordenar

        Caso base: sublista de 1 elemento ya está ordenada
        Paso 1. encuentra la posición de la mitad de la lista a ordenar
        Paso 2. ordenamiento recursivo de la mitad de lista entre [lo, mid]
        Paso 3. ordenamiento recursivo de la mitad de lista entre [mid+1, hi]
        Paso 4. mezcla de las dos mitades ordenadas de lst

    """
    if lo < hi:
        return  #Si ya no es necesario  hacer hacer recusión que no haga nada.
    mid = (lo + hi) // 2

    merge_sort_recursive(lst, aux_list, sort_crit, lo, mid)
    merge_sort_recursive(lst, aux_list, sort_crit, mid + 1, hi)
    merge(lst, aux_list, sort_crit, lo, mid, hi)

def merge(lst, aux_list, sort_crit, lo, mid, hi):
    """
    Ordenar el rango [lo, hi] en lst mezclando sus mitades ordenadas en rangos [lo, mid] y [mid+1, hi]
    Args:
        lst: lista a ordenar
        aux_lst: lista auxiliar del mismo tamaño de la original para facilitar la mezcla
        sort_crit: función que da un orden total a los elementos de la lista
        lo: posición del primer elemento en el rango de elementos a ordenar
        mid: posición del elemento de la mitad en el rango de elementos a ordenar
        hi: posición del ultimo elemento en el rango de elementos a ordenar
    """
    for k in range(lo, hi + 1):
        change_info(aux_list, k, get_element(lst, k))

    i = lo      # índice para la mitad izquierda [lo, mid]
    j = mid + 1 # índice para la mitad derecha [mid+1, hi]

    # Mezclar las dos mitades ordenadas
    for k in range(lo, hi + 1):
        if i > mid:  # Se acabó la mitad de la izquierda
            change_info(lst, k, get_element(aux_list, j))
            j += 1
        elif j > hi:  # Se acabó la mitad de la derecha
            change_info(lst, k, get_element(aux_list, i))
            i += 1
        elif sort_crit(get_element(aux_list, j), get_element(aux_list, i)):
            change_info(lst, k, get_element(aux_list, j))
            j += 1
        else:
            change_info(lst, k, get_element(aux_list, i))
            i += 1

def default_sort_criteria(element_1, element_2):
    
    if isinstance(element_1, dict) and isinstance(element_2, dict):
        return float(element_1.get("average_rating", 0)) < float(element_2.get("average_rating", 0))
    return element_1 < element_2

def shell_sort(my_list, sort_crit):
    
    n = size(my_list)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = get_element(my_list, i)
            j = i
            while j >= gap and sort_crit(temp, get_element(my_list, j - gap)) < 0:
                change_info(my_list, j, get_element(my_list, j - gap))
                j -= gap
            change_info(my_list, j, temp)
        gap //= 2

    return my_list

def iterator(array_list):
    """
    Retorna un generador para recorrer los elementos de la lista.
    Es útil cuando otras funciones necesitan iterar sobre la lista.
    """
    for element in array_list['elements']:
        yield element