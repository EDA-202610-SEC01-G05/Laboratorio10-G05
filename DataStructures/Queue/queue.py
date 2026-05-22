def new_queue():
    queue = {'size': 0,
            'elements': []}
    return queue

def enqueue(cola, element):
    cola["elements"].append(element)
    cola["size"] += 1
    return cola

def dequeue(cola):
    if is_empty(cola):
        raise Exception("EmptyStructureError: queue is empty")
    cola["size"] -= 1
    return cola["elements"].pop(0)

def is_empty(cola):
    return cola["size"] == 0

def peek(cola):
    if is_empty(cola):
        raise Exception("EmptyStructureError: queue is empty")
    return cola["elements"][0]

def size(cola):
    return cola["size"]
