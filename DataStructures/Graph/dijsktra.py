from DataStructures.Graph import dijsktra_structure as dijkstra_struct
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack as st
from DataStructures.Priority_queue import priority_queue as pq
import math
from DataStructures.List import array_list as alt


from DataStructures.Graph import dijsktra_structure as dijkstra_struct
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack as st
from DataStructures.Priority_queue import priority_queue as pq
from DataStructures.Priority_queue import pq_entry as pqe  # ← AGREGAR ESTA IMPORTACIÓN
import math
from DataStructures.List import array_list as alt

def dijkstra(my_graph, source):
    """Algoritmo de Dijkstra - CORREGIDO con importación correcta"""
    # Verificar que el vértice source existe
    if not mp.contains(my_graph['vertices'], source):
        raise Exception("El vértice source no existe en el grafo")

    # Obtener el orden del grafo
    g_order = mp.size(my_graph['vertices'])

    # Crear la estructura de Dijkstra
    structure = dijkstra_struct.new_dijsktra_structure(source, g_order)

    # Inicializar las distancias para todos los vértices
    vertices_list = mp.key_set(my_graph['vertices'])
    
    # Inicializar todos los vértices
    for i in range(alt.size(vertices_list)):
        vertex_key = alt.get_element(vertices_list, i)
        
        if vertex_key == source:
            vertex_info = {
                'marked': False,
                'edge_from': None,
                'dist_to': 0.0
            }
            # Insertar en la cola de prioridad
            pq.insert(structure['pq'], 0.0, vertex_key)
        else:
            vertex_info = {
                'marked': False,
                'edge_from': None,
                'dist_to': float('inf')
            }
        
        mp.put(structure['visited'], vertex_key, vertex_info)

    # Procesar la cola de prioridad
    while not pq.is_empty(structure['pq']):
        # Extraer el elemento de la priority queue
        pq_element = pq.remove(structure['pq'])
        
        # Usar pq_entry para obtener el valor (vértice)
        current_vertex = pqe.get_value(pq_element)  # ← CORRECCIÓN
        current_priority = pqe.get_priority(pq_element)
        
        current_info = mp.get(structure['visited'], current_vertex)
        
        # Si ya fue marcado, saltar a la siguiente iteración
        if current_info['marked']:
            continue

        # Marcar el vértice actual
        current_info['marked'] = True
        mp.put(structure['visited'], current_vertex, current_info)

        # Obtener el objeto vértice del grafo
        vertex_obj = mp.get(my_graph['vertices'], current_vertex)
        if vertex_obj is not None:
            # Obtener los vértices adyacentes
            adjacents_map = vertex_obj['adjacents']
            adj_keys = mp.key_set(adjacents_map)

            for j in range(alt.size(adj_keys)):
                adj_key = alt.get_element(adj_keys, j)
                edge = mp.get(adjacents_map, adj_key)

                if edge is not None:
                    # Obtener información del vértice adyacente
                    adj_info = mp.get(structure['visited'], adj_key)
                    if adj_info is not None and not adj_info['marked']:
                        # Calcular nueva distancia
                        new_dist = current_info['dist_to'] + edge['weight']

                        # Si encontramos un camino más corto
                        if new_dist < adj_info['dist_to']:
                            # Actualizar información del vértice adyacente
                            adj_info['dist_to'] = new_dist
                            adj_info['edge_from'] = current_vertex
                            
                            # Actualizar en la estructura
                            mp.put(structure['visited'], adj_key, adj_info)

                            # Insertar/actualizar en la cola de prioridad
                            pq.insert(structure['pq'], new_dist, adj_key)

    return structure


def dist_to(key_v, aux_structure):
    """
    Retorna el costo para llegar del vértice source al vértice vertex.

    Args:
        key_v (any): El vértice destino
        aux_structure (dijsktra_structure): La estructura de búsqueda

    Returns:
        float: El costo total para llegar de source a vertex. Infinito si no existe camino
    """
    vertex_info = mp.get(aux_structure['visited'], key_v)
    if vertex_info is None:
        return float('inf')
    
    return vertex_info['dist_to']


def has_path_to(key_v, aux_structure):
    """
    Indica si hay camino entre source y vertex.

    Args:
        key_v (any): El vértice de destino
        aux_structure (dijsktra_structure): La estructura de búsqueda

    Returns:
        bool: True si existe camino, False en caso contrario
    """
    vertex_info = mp.get(aux_structure['visited'], key_v)
    if vertex_info is None:
        return False
    
    # Hay camino si la distancia es finita
    return vertex_info['dist_to'] < float('inf')


def path_to(key_v, aux_structure):
    """
    Retorna el camino entre source y vertex en una pila.

    Args:
        key_v (any): El vértice de destino
        aux_structure (dijsktra_structure): La estructura de búsqueda

    Returns:
        stack: Una pila con el camino entre source y vertex (el source estará en el tope)

    Raises:
        Exception: Si no existe camino
    """
    # Verificar si existe camino
    if not has_path_to(key_v, aux_structure):
        raise Exception("No existe camino desde el vértice source al vértice destino")

    # Crear pila para el camino
    path_stack = st.new_stack()
    current_vertex = key_v

    # Reconstruir el camino desde el destino hasta el origen
    while current_vertex is not None:
        st.push(path_stack, current_vertex)
        vertex_info = mp.get(aux_structure['visited'], current_vertex)
        current_vertex = vertex_info['edge_from']

    return path_stack
# Función auxiliar para debugging
def print_dijkstra_structure(structure):
    """
    Imprime la estructura de Dijkstra para debugging.

    Args:
        structure (dijsktra_structure): La estructura a imprimir
    """
    print("Estructura Dijkstra:")
    print(f"Source: {structure['source']}")
    print("Visited vertices:")

    visited_map = structure['visited']
    keys = mp.key_set(visited_map)

    for i in range(mp.size(visited_map)):
        key = mp.get(keys, i)
        if key is not None:
            info = mp.get(visited_map, key)
            if info is not None:
                dist = info['dist_to']
                marked = info['marked']
                edge_from = info['edge_from']
                dist_str = dist if dist < float('inf') else "inf"
                print(f"  {key}: dist={dist_str}, marked={marked}, from={edge_from}")