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

