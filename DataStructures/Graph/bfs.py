from DataStructures.Map import map_linear_probing as mp
from DataStructures.Queue import queue as q
from DataStructures.Stack import stack as st
from DataStructures.Graph import digraph as dg
from DataStructures.List import single_linked_list as lt
from DataStructures.List import array_list as alt

def bfs(my_graph, source):
    """
    Inicia un recorrido Breadth First Search (BFS) sobre el grafo a partir de un vértice inicial.

    Args:
        my_graph (digraph): El grafo a recorrer
        source (any): Llave del vértice de inicio del recorrido

    Returns:
        dict: Estructura con los resultados del recorrido BFS
    """
    # Crear estructura para almacenar el recorrido
    visited_map = mp.new_map(num_elements=30000, load_factor=0.7, prime=109345121)

    # Verificar que el vértice source existe
    if not dg.contains_vertex(my_graph, source):
        return visited_map

    # Inicializar el vértice origen
    vertex_data = {
        'edge_from': None,
        'dist_to': 0
    }
    mp.put(visited_map, source, vertex_data)

    # Ejecutar BFS
    bfs_result = bfs_vertex(my_graph, source, visited_map)

    return bfs_result

def bfs_vertex(my_graph, source, visited_map):
    """Función auxiliar para calcular un recorrido BFS - CORREGIDA con índices 0-based"""
    # Crear cola para BFS
    queue = q.new_queue()
    q.enqueue(queue, source)

    while not q.is_empty(queue):
        # Sacar el siguiente vértice de la cola
        current_vertex = q.dequeue(queue)
        current_info = mp.get(visited_map, current_vertex)

        # Si current_info es None, continuar
        if current_info is None:
            continue

        # Obtener vértices adyacentes
        adj_vertices = dg.adjacents(my_graph, current_vertex)
        
        if adj_vertices is None:
            continue

        # **CORRECCIÓN: Usar índices 0-based**
        size = alt.size(adj_vertices)
        i = 0  # Cambiado de 1 a 0
        while i < size:  # Cambiado de i <= size a i < size
            try:
                adj_vertex_info = alt.get_element(adj_vertices, i)  # Índice 0-based
                
                # Extraer el ID del vértice adyacente
                if isinstance(adj_vertex_info, tuple):
                    adj_vertex = adj_vertex_info[0]
                else:
                    adj_vertex = adj_vertex_info

                # Verificar si el vértice existe en el grafo
                if not dg.contains_vertex(my_graph, adj_vertex):
                    i += 1
                    continue

                # Si el vértice adyacente no ha sido visitado
                if not mp.contains(visited_map, adj_vertex):
                    # Calcular nueva distancia
                    new_distance = current_info['dist_to'] + 1

                    # Guardar información del vértice
                    vertex_data = {
                        'edge_from': current_vertex,
                        'dist_to': new_distance
                    }
                    mp.put(visited_map, adj_vertex, vertex_data)

                    # Encolar el vértice para procesar sus adyacentes
                    q.enqueue(queue, adj_vertex)
                
            except Exception as e:
                print(f"DEBUG: Error procesando adyacente {i} de '{current_vertex}': {e}")
            
            i += 1

    return visited_map
def has_path_to(visited_map, key_v):  # <- CORREGIR ORDEN DE PARÁMETROS
    """
    Indica si existe un camino entre el vértice source y el vértice vertex.
    CORREGIDA - orden de parámetros
    """
    if not isinstance(visited_map, dict):
        return False
        
    # Verificar que el vértice existe en el mapa de visitados
    return mp.contains(visited_map, key_v)

def path_to(visited_map, key_v):  # <- CORREGIR ORDEN DE PARÁMETROS
    """
    Retorna el camino entre el vértice source y el vértice vertex.
    CORREGIDA - orden de parámetros
    """
    if not has_path_to(visited_map, key_v):
        print(f"DEBUG: No hay camino registrado a '{key_v}' en visited_map")
        return None

    # Reconstruir el camino desde el destino hasta el origen
    path = st.new_stack()
    current_vertex = key_v

    print(f"DEBUG: Reconstruyendo camino desde '{key_v}'")

    max_iterations = 1000
    iteration = 0
    
    while current_vertex is not None and iteration < max_iterations:
        st.push(path, current_vertex)
        print(f"DEBUG: Agregando al camino: '{current_vertex}'")
        
        vertex_info = mp.get(visited_map, current_vertex)
        if vertex_info is None:
            break
            
        current_vertex = vertex_info['edge_from']
        iteration += 1

    if iteration >= max_iterations:
        print("DEBUG: Advertencia - posible ciclo infinito en path_to")
    
    final_size = st.size(path)
    print(f"DEBUG: Camino reconstruido con {final_size} vértices")
    return path

def dist_to(visited_map, key_v):
    """
    Retorna la distancia entre el vértice source y el vértice vertex.
    """
    if not has_path_to(visited_map, key_v):
        return float('inf')
        
    vertex_info = mp.get(visited_map, key_v)
    if vertex_info is None:
        return float('inf')
        
    return vertex_info['dist_to']
