from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack as st
from DataStructures.Graph import digraph as dg
from DataStructures.Graph import vertex as vtx

from DataStructures.List import array_list as alt

def dfs(my_graph, source):
    """
    Inicia un recorrido Depth First Search (DFS) sobre el grafo my_graph a partir de un vértice inicial.
    VERSIÓN CORREGIDA
    """
    # Crear estructura para almacenar el recorrido
    g_order = dg.order(my_graph)
    
    search_structure = {
        'marked': mp.new_map(num_elements=g_order, load_factor=0.5),
        'edge_to': mp.new_map(num_elements=g_order, load_factor=0.5),
        'start_vertex': source
    }

    # Verificar que el vértice source existe
    if not dg.contains_vertex(my_graph, source):
        print(f"ERROR: Vértice source '{source}' no existe en el grafo")
        return search_structure

    print(f"DEBUG: Iniciando DFS desde '{source}'")
    
    # Inicializar el vértice source
    mp.put(search_structure['edge_to'], source, None)
    
    # Ejecutar DFS recursivo
    dfs_vertex(my_graph, source, search_structure)

    return search_structure



def dfs_vertex(my_graph, vertex_key, search_structure):
    """DFS recursivo - VERSIÓN CORREGIDA con índices 0-based"""
    # Marcar el vértice como visitado
    mp.put(search_structure['marked'], vertex_key, True)
    print(f"DEBUG: Visitando vértice '{vertex_key}'")

    try:
        # Obtener vértices adyacentes
        adj_vertices = dg.adjacents(my_graph, vertex_key)
        
        if adj_vertices is None:
            print(f"DEBUG: adj_vertices es None para '{vertex_key}'")
            return

        # Verificar que es un array_list válido
        if not isinstance(adj_vertices, dict) or 'elements' not in adj_vertices:
            print(f"DEBUG: adj_vertices no es un array_list válido para '{vertex_key}': {type(adj_vertices)}")
            return
            
        # Obtener tamaño correctamente
        adj_size = alt.size(adj_vertices)
        print(f"DEBUG: Vértice '{vertex_key}' tiene {adj_size} adyacentes")

        # Si no hay adyacentes, terminar
        if adj_size == 0:
            print(f"DEBUG: No hay adyacentes para '{vertex_key}'")
            return

        # **CORRECCIÓN: Usar índices 0-based (0 a adj_size-1)**
        for i in range(adj_size):  # Cambiado de range(1, adj_size + 1) a range(adj_size)
            try:
                # array_list usa índices 0-based
                adj_vertex = alt.get_element(adj_vertices, i)  # i va de 0 a adj_size-1
                print(f"DEBUG: Procesando adyacente {i}: '{adj_vertex}'")
                
                if adj_vertex is None:
                    print(f"DEBUG: Adyacente {i} es None, saltando")
                    continue
                    
                # Verificar si ya fue visitado
                is_marked = mp.contains(search_structure['marked'], adj_vertex)
                if is_marked:
                    marked_value = mp.get(search_structure['marked'], adj_vertex)
                    if marked_value:
                        print(f"DEBUG: '{adj_vertex}' ya visitado, saltando")
                        continue
                
                print(f"DEBUG: Explorando '{adj_vertex}' desde '{vertex_key}'")
                # Registrar el camino y continuar DFS
                mp.put(search_structure['edge_to'], adj_vertex, vertex_key)
                dfs_vertex(my_graph, adj_vertex, search_structure)
                
            except Exception as e:
                print(f"DEBUG: Error en adyacente {i} de '{vertex_key}': {e}")
                continue
                
    except Exception as e:
        print(f"DEBUG: Error general en vértice '{vertex_key}': {e}")



def adjacents(my_graph, key_u):
    """
    Retorna una lista con las llaves de los vértices adyacentes al vértice con llave key_u.
    VERSIÓN SIMPLIFICADA - Ya sabemos que key_set funciona
    """
    # Buscar el vértice en el grafo
    vertex = mp.get(my_graph['vertices'], key_u)

    # Si el vértice no existe, retornar lista vacía
    if vertex is None:
        return alt.new_list()

    # Obtener los adyacentes del vértice
    adjacents_map = vtx.get_adjacents(vertex)
    
    # Si no hay adyacentes, retornar lista vacía
    if adjacents_map is None:
        return alt.new_list()
    
    # Obtener las llaves usando key_set (que sabemos que funciona)
    try:
        keys = mp.key_set(adjacents_map)
        # Verificar que es un array_list válido
        if isinstance(keys, dict) and 'elements' in keys and 'size' in keys:
            return keys
        else:
            return alt.new_list()
            
    except Exception as e:
        print(f"ERROR: No se pudieron obtener adyacentes de '{key_u}': {e}")
        return alt.new_list()


def has_path_to(key_v, search_structure):
    """Versión corregida"""
    if not isinstance(search_structure, dict) or 'marked' not in search_structure:
        return False
        
    marked_map = search_structure['marked']
    return mp.contains(marked_map, key_v) and mp.get(marked_map, key_v)

def path_to(key_v, search_structure):
    """Versión corregida"""
    if not has_path_to(key_v, search_structure):
        print(f"DEBUG: No hay camino a '{key_v}'")
        return None

    path_stack = st.new_stack()
    current = key_v
    
    print(f"DEBUG: Reconstruyendo camino desde '{key_v}'")
    
    max_iterations = 1000  # Prevenir loops infinitos
    iteration = 0
    
    while current is not None and iteration < max_iterations:
        st.push(path_stack, current)
        
        if current == search_structure['start_vertex']:
            break
            
        current = mp.get(search_structure['edge_to'], current)
        iteration += 1
    
    if iteration >= max_iterations:
        print("DEBUG: Advertencia - posible ciclo infinito en path_to")
    
    print(f"DEBUG: Camino reconstruido con {st.size(path_stack)} vértices")
    return path_stack