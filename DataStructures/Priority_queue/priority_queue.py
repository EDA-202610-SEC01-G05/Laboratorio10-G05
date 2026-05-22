from DataStructures.Priority_queue import pq_entry as pq

from DataStructures.List import array_list as alt

def new_heap(is_min_pq=True):
    heap = {
        'elements': alt.new_list(),
        'size': 0,
        'cmp_function': None
    }

    # Agregar elemento None en la posición 0
    alt.add_first(heap['elements'], None)

    if is_min_pq:
        heap['cmp_function'] = default_compare_lower_value
    else:
        heap['cmp_function'] = default_compare_higher_value

    return heap



def default_compare_higher_value(father_node, child_node):
    if pq.get_priority(father_node) >= pq.get_priority(child_node):
        return True
    return False

def default_compare_lower_value(father_node, child_node):
    if pq.get_priority(father_node) <= pq.get_priority(child_node):
      return True
    return False

def priority(my_heap, parent, child): #Es usada en sink y swim
  return my_heap["cmp_function"](parent, child)


def insert(my_heap, priority, value):
    # Crear una nueva entrada tipo diccionario
    nueva_pareja = pq.new_pq_entry(priority, value)

    alt.add_last(my_heap['elements'], nueva_pareja)
    my_heap['size'] += 1

    # Reordenar hacia arriba
    swim(my_heap, my_heap['size'])


def exchange(my_heap, pos1, pos2):
    """
    Intercambia dos elementos en el heap
    """
    temp = my_heap["elements"][pos1]
    my_heap["elements"][pos1] = my_heap["elements"][pos2]
    my_heap["elements"][pos2] = temp

def swim(my_heap, pos):
    while pos > 1:
        parent_index = pos // 2

        padre = alt.get_element(my_heap['elements'], parent_index)
        actual = alt.get_element(my_heap['elements'], pos)

        # Si ya cumple condición del heap, detenemos
        if my_heap['cmp_function'](padre, actual):
            break

        # Intercambiar padre y actual
        alt.change_info(my_heap['elements'], parent_index, actual)
        alt.change_info(my_heap['elements'], pos, padre)

        # Subimos el índice
        pos = parent_index


def is_empty(my_heap):
  if my_heap["size"] == 0:
    return True
  else:
    return False

def get_first_priority(my_heap):
  if is_empty(my_heap):
        return None
  else:
        first_element = alt.get_element(my_heap["elements"], 1)
        return pq.get_priority(first_element)

def remove(my_heap):
    if is_empty(my_heap):
        return None
    
    # Guardar el elemento completo a retornar
    elemento_raiz = alt.get_element(my_heap['elements'], 1)
    
    # Mover el último elemento a la raíz
    ultimo_elemento = alt.get_element(my_heap['elements'], my_heap['size'])
    alt.change_info(my_heap['elements'], 1, ultimo_elemento)

    # Eliminar el último elemento
    alt.remove_last(my_heap['elements'])
    my_heap['size'] -= 1

    # Reordenar hacia abajo
    if my_heap['size'] > 0:
        sink(my_heap, 1)

    return elemento_raiz  # ← Retornar el elemento completo


def sink(my_heap, pos):
    while 2 * pos <= my_heap['size']:
        child_index = 2 * pos

        actual = alt.get_element(my_heap['elements'], pos)
        hijo_izq = alt.get_element(my_heap['elements'], child_index)

        # Escoger el hijo con mejor prioridad
        if child_index < my_heap['size']:
            hijo_der = alt.get_element(my_heap['elements'], child_index + 1)
            if not my_heap['cmp_function'](hijo_izq, hijo_der):
                child_index += 1
                hijo_izq = hijo_der

        hijo_seleccionado = alt.get_element(my_heap['elements'], child_index)

        if my_heap['cmp_function'](actual, hijo_seleccionado):
            break

        # Intercambiar
        alt.change_info(my_heap['elements'], pos, hijo_seleccionado)
        alt.change_info(my_heap['elements'], child_index, actual)

        pos = child_index


def is_present_value(my_heap, value):
  """Busca si ya existe una entrada en el heap cuyo valor sea el value. Si existe
   se retorna la posición de la entrada que contiene el value. Si No existe se retorna el valor -1.
  """
  if is_empty(my_heap):
        return -1

    # Recorrer todos los elementos del heap (desde la posición 1 hasta size)
  for pos in range(1, size(my_heap) + 1):
      current_element = alt.get_element(my_heap["elements"], pos)
      current_value = pq.get_value(current_element)

      # Comparar el valor actual con el valor buscado
      if current_value == value:
          return pos

  return -1


def contains(my_heap, value):
  if is_empty(my_heap):
        return False

  # Recorrer todos los elementos del heap (desde la posición 1 hasta size)
  for pos in range(1, size(my_heap) + 1):
    current_element = alt.get_element(my_heap["elements"], pos)
    current_value = pq.get_value(current_element)

    # Comparar el valor actual con el valor buscado
    if current_value == value:
      return True

  return False

def size(my_heap):
  return  my_heap["size"]


def improve_priority(my_heap, priority, value):
  """
  Mejorar la prioridad de la pq_entry que tenga el value dado. Funciona para MinPQ y MaxPQ.
  """
  pass


