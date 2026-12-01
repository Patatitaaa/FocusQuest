from almacenamiento import guardar_tareas
def anadir_tarea(tareas, tarea):
    if not tarea.strip():
        return 'vacía'
    elif tarea in tareas:
        return 'dupe'
    else:
        tareas.append(tarea)
        if guardar_tareas(tareas):
            return 'anadida'
        else:
            print('No se ha añadido la tarea.')
            tareas.remove(tarea)
            return 'error'

def eliminar_tarea(tareas, elim):
    if elim in tareas:
        indice = tareas.index(elim)
        tareas.pop(indice)

        if guardar_tareas(tareas):
            return True

        tareas.insert(indice, elim)
        print('No se ha podido eliminar la tarea.')
        return False

    return False

def mostrar_tareas(tareas):
    cont = 1
    if len(tareas) == 0:
        print('No tienes tareas que mirar!')
    else:
        for cont, tarea in enumerate(tareas, start=1):
            print('TAREA nª', cont, tarea)