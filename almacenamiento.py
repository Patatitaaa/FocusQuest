import json 

def guardar_tareas(tareas, ruta='tareas.json'):
    try:
        with open(ruta, 'w', encoding='utf-8') as archivo:
            json.dump(tareas, archivo, ensure_ascii=False, indent=4)
            return True
    except OSError:
        print("No se pudo guardar el archivo.")
        return False

def cargar_tareas(ruta='tareas.json'):
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)

            if isinstance(datos, list):
                if all(isinstance(tarea, str) for tarea in datos):
                    return datos

            print('Error: el archivo no contiene una lista válida de tareas.')
            return []

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print('Error: el archivo JSON está vacío o tiene un formato incorrecto.')
        return []