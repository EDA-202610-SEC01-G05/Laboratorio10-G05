from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as lst
from DataStructures.Graph import vertex as vtx
from DataStructures.Graph import edge as edg
from DataStructures.List import single_linked_list as lt

def new_graph(order):
    """
    Crea un grafo dirigido vacío.

    Args:
        order (int): Número inicial de vértices para el grafo

    Returns:
        digraph: Grafo vacío (sin vértices ni arcos)
    """
    return {
        'vertices': mp.new_map(order, 0.5),  # Mapa para almacenar los vértices
        'num_edges': 0  # Contador de arcos
    }

def insert_vertex(my_graph, key_u, info_u):
    """
    Agrega un nuevo vértice al grafo.

    Args:
        my_graph (digraph): Grafo al que se agrega el vértice
        key_u (any): Llave del nuevo vértice
        info_u (any): Información asociada al vértice

    Returns:
        digraph: Grafo con el nuevo vértice
    """
    # Crear vértice usando el módulo de vértices
    vertex = vtx.new_vertex(key_u, info_u)

    # Agregar vértice al mapa de vértices del grafo
    my_graph['vertices'] = mp.put(my_graph['vertices'], key_u, vertex)
    return my_graph

def update_vertex_info(my_graph, key_u, new_info_u):
    """
    Actualiza la información de un vértice con la llave dada.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice a actualizar
        new_info_u (any): Nueva información para el vértice

    Returns:
        digraph: Grafo con la información del vértice actualizada
    """
    # Verificar si el vértice existe
    vertex = mp.get(my_graph['vertices'], key_u)
    if vertex is not None:
        # Actualizar información del vértice usando el módulo de vértices
        vtx.set_value(vertex, new_info_u)
        my_graph['vertices'] = mp.put(my_graph['vertices'], key_u, vertex)

    return my_graph

def remove_vertex(my_graph, key_u):
    """
    Elimina un vértice del grafo.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice a eliminar

    Returns:
        digraph: Grafo sin el vértice
    """
    # Verificar si el vértice existe
    vertex = mp.get(my_graph['vertices'], key_u)
    if vertex is None:
        return my_graph

    # Eliminar todos los arcos que apuntan a este vértice
    vertices_list = mp.key_set(my_graph['vertices'])
    for i in range(lst.size(vertices_list)):
        other_key = lst.get(vertices_list, i)
        if other_key != key_u:
            other_vertex = mp.get(my_graph['vertices'], other_key)
            # Eliminar arco desde other_vertex hacia key_u
            if mp.contains(vtx.get_adjacents(other_vertex), key_u):
                adjacents = vtx.get_adjacents(other_vertex)
                adjacents = mp.remove(adjacents, key_u)
                # Actualizar el vértice con los nuevos adyacentes
                other_vertex['adjacents'] = adjacents
                my_graph['num_edges'] -= 1
                my_graph['vertices'] = mp.put(my_graph['vertices'], other_key, other_vertex)

    # Contar arcos desde este vértice para eliminar del total
    edges_from_vertex = mp.size(vtx.get_adjacents(vertex))
    my_graph['num_edges'] -= edges_from_vertex

    # Eliminar el vértice
    my_graph['vertices'] = mp.remove(my_graph['vertices'], key_u)

    return my_graph

def add_edge(my_graph, key_u, key_v, weight=1.0):
    """
    Agrega un arco dirigido desde el vértice u al vértice v.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice origen
        key_v (any): Llave del vértice destino
        weight (float): Peso del arco (por defecto 1.0)

    Returns:
        digraph: Grafo con el nuevo arco

    Raises:
        Exception: Si alguno de los vértices no existe
    """
    # Verificar si ambos vértices existen
    vertex_u = mp.get(my_graph['vertices'], key_u)
    if vertex_u is None:
        raise Exception("El vertice u no existe")

    vertex_v = mp.get(my_graph['vertices'], key_v)
    if vertex_v is None:
        raise Exception("El vertice v no existe")

    # Verificar si el arco ya existe
    existing_edge = vtx.get_edge(vertex_u, key_v)
    if existing_edge is None:
        my_graph['num_edges'] += 1

    # Agregar arco usando el módulo de vértices
    vertex_u = vtx.add_adjacent(vertex_u, key_v, weight)
    my_graph['vertices'] = mp.put(my_graph['vertices'], key_u, vertex_u)

    return my_graph

def contains_vertex(my_graph, key_u):
    """
    Retorna True si el vértice existe en el grafo.
    """
    return mp.contains(my_graph['vertices'], key_u)

def order(my_graph):
    """
    Retorna el número de vértices en el grafo.

    Args:
        my_graph (digraph): Grafo sobre el que se opera

    Returns:
        int: Número de vértices
    """
    return mp.size(my_graph['vertices'])

def size(my_graph):
    """
    Retorna el número de arcos en el grafo.

    Args:
        my_graph (digraph): Grafo sobre el que se opera

    Returns:
        int: Número de arcos
    """
    return my_graph['num_edges']

def vertices(my_graph):
    """
    Retorna una lista con todas las llaves de los vértices del grafo.

    Args:
        my_graph (digraph): Grafo sobre el que se opera

    Returns:
        array_list: Lista de llaves de vértices
    """
    return mp.key_set(my_graph['vertices'])


def degree(my_graph, key_u):
    """
    Retorna el grado de salida de un vértice (número de arcos que salen del vértice).

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice

    Returns:
        int: Número de arcos que salen del vértice
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    # Si el vértice no existe, retornar 0
    if vertex is None:
        return 0

    # Usar la función degree del módulo vertex para obtener el grado
    return vtx.degree(vertex)
def adjacents(my_graph, key_u):
    """
    Retorna una lista con las llaves de los vértices adyacentes al vértice con llave key_u.
    VERSIÓN ALTERNATIVA - Obtiene adyacentes directamente de la tabla
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    if vertex is None:
        return lst.new_list()

    # Obtener los adyacentes del vértice
    adjacents_map = vtx.get_adjacents(vertex)
    
    if adjacents_map is None:
        return lst.new_list()
    
    # Crear lista manualmente iterando sobre la tabla del mapa
    key_list = lst.new_list()
    
    try:
        # Acceder directamente a la tabla del mapa
        if ('table' in adjacents_map and 
            'elements' in adjacents_map['table'] and 
            isinstance(adjacents_map['table']['elements'], list)):
            
            table_elements = adjacents_map['table']['elements']
            
            for entry in table_elements:
                if (entry and 
                    entry.get('key') is not None and 
                    entry['key'] != '__EMPTY__' and
                    entry['key'] != ''):
                    
                    lst.add_last(key_list, entry['key'])
                    print(f"DEBUG: Agregado adyacente '{entry['key']}' para '{key_u}'")
        
        # Si no encontramos nada, intentar con key_set como fallback
        if lst.size(key_list) == 0:
            print(f"DEBUG: Usando key_set como fallback para '{key_u}'")
            keys = mp.key_set(adjacents_map)
            if isinstance(keys, dict) and 'elements' in keys:
                for element in keys['elements']:
                    if element is not None:
                        lst.add_last(key_list, element)
                        
    except Exception as e:
        print(f"ERROR obteniendo adyacentes de '{key_u}': {e}")
    
    final_size = lst.size(key_list)
    print(f"DEBUG: adjacents para '{key_u}' retorna {final_size} elementos")
    return key_list




def vertices(my_graph):
    """
    Retorna una lista con todas las llaves de los vértices del grafo.

    Args:
        my_graph (digraph): Grafo sobre el que se opera

    Returns:
        array_list: Lista de llaves de vértices
    """
    # Retornar todas las llaves del mapa de vértices
    return mp.key_set(my_graph['vertices'])

def edges_vertex(my_graph, key_u):
    """
    Retorna una lista con todos los arcos que salen del vértice con llave key_u.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice

    Returns:
        array_list: Lista de arcos del vértice
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    # Si el vértice no existe, retornar lista vacía
    if vertex is None:
        return lst.new_list()

    # Obtener todos los arcos del vértice
    adjacents_map = vtx.get_adjacents(vertex)
    edges_list = lst.new_list()

    # Recorrer todos los elementos del mapa de adyacentes
    keys = mp.key_set(adjacents_map)
    for i in range(lst.size(keys)):
        key_v = lst.get(keys, i)
        edge = mp.get(adjacents_map, key_v)
        lst.add_last(edges_list, edge)

    return edges_list

def get_vertex(my_graph, key_u):
    """
    Obtiene un vértice por su llave.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice

    Returns:
        any: Información del vértice o None si no se encuentra
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    # Si el vértice existe, retornar su información, de lo contrario None
    return vtx.get_value(vertex) if vertex is not None else None

def update_vertex_info(my_graph, key_u, new_info_u):
    """
    Actualiza la información de un vértice con la llave dada.

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice a actualizar
        new_info_u (any): Nueva información para el vértice

    Returns:
        digraph: Grafo con la información del vértice actualizada
    """
    # Verificar si el vértice existe
    vertex = mp.get(my_graph['vertices'], key_u)

    if vertex is not None:
        # Actualizar información del vértice usando el módulo de vértices
        vtx.set_value(vertex, new_info_u)
        # Actualizar el vértice en el mapa del grafo
        my_graph['vertices'] = mp.put(my_graph['vertices'], key_u, vertex)

    return my_graph

# Para logic.py - función más específica para obtener información del vértice
def get_vertex_information(my_graph, key_u):
    """
    Obtiene información completa de un vértice (incluyendo sus arcos).

    Args:
        my_graph (digraph): Grafo sobre el que se opera
        key_u (any): Llave del vértice

    Returns:
        dict: Diccionario con información completa del vértice
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    # Si el vértice no existe, retornar None
    if vertex is None:
        return None

    # Construir información completa del vértice
    vertex_info = {
        'key': vtx.get_key(vertex),
        'value': vtx.get_value(vertex),
        'degree': vtx.degree(vertex),
        'adjacents': []
    }

    # Obtener información de todos los arcos adyacentes
    adjacents_map = vtx.get_adjacents(vertex)
    keys = mp.key_set(adjacents_map)

    for i in range(lst.size(keys)):
        key_v = lst.get(keys, i)
        edge = mp.get(adjacents_map, key_v)
        vertex_info['adjacents'].append({
            'to': edg.to(edge),
            'weight': edg.weight(edge)
        })

    return vertex_info

def degree_total(my_graph, key_u):
    """
    Retorna el grado total (entrante + saliente) de un vértice
    """
    # Grado de salida
    out_degree = degree(my_graph, key_u)
    
    # Grado de entrada - necesitaríamos contar cuántos arcos apuntan a este vértice
    in_degree = 0
    vertices_list = vertices(my_graph)
    
    for i in range(lt.size(vertices_list)):
        other_vertex_key = lt.get_element(vertices_list, i)
        adjacents_list = adjacents(my_graph, other_vertex_key)
        
        # Verificar si key_u está en los adyacentes de other_vertex_key
        for j in range(lt.size(adjacents_list)):
            if lt.get_element(adjacents_list, j) == key_u:
                in_degree += 1
                break
    
    return out_degree + in_degree