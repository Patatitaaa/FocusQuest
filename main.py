from almacenamiento import cargar_tareas



def mostrar_menu():
    print('*1 - AÑADIR UNA TAREA A LA LISTA*')
    print('*2 . ELIMINAR UNA TAREA DE LA LISTA*')
    print('*3 - MIRAR TU LISTA DE TAREAS*')
    print('*0 - SALIR DE FOCUSQUEST*')
    print('Selecciona una opción válida: 0, 1, 2 o 3.')

def main(tareas):

    print('*BIENVENIDO A FOCUSQUEST*')
    print('*Tu programa para asignación, eliminación y listado de tareas*')
    print('*¿Qué quieres hacer hoy?*')

    mostrar_menu()

    res = input('')

    while res != '0':
        if res == '1':
            while input('¿Quieres añadir una tarea?').strip().lower() == 'sí':
                tarea = input('describe la tarea:').strip()
                resultado = anadir_tarea(tareas, tarea)
                if resultado == 'anadida':
                    print('Se ha añadido la tarea.')
                elif resultado == 'dupe':
                    print('La tarea ya existe.')
                elif resultado == 'vacía':
                    print('La tarea no tiene contenido.')
                elif resultado == 'error':
                    print('No se ha añadido la tarea.')
        elif res == '2':
            if len(tareas) == 0:
                print('No tienes tareas que eliminar!')
            else:
                elim = input('¿Qué tarea quieres eliminar?').strip()
                if eliminar_tarea(tareas, elim):
                    print('La tarea', elim, 'se ha eliminado.')
                else:
                    print('La tarea no se ha encontrado.')


        elif res == '3':
            mostrar_tareas(tareas)
        else:
            print('Opción no válida. Prueba otro comando!')
        mostrar_menu()
        res = input('¿Qué quieres hacer ahora?')
if __name__ == "__main__":
    tareas = cargar_tareas()
    main(tareas)
