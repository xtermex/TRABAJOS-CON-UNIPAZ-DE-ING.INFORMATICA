tareas = {}
siguiente_id = 1

def agregar_tarea(descripcion: str) -> int:
    global siguiente_id
    tareas[siguiente_id] = {
        "descripcion": descripcion,
        "estado": "Pendiente"
    }
    id_agregado = siguiente_id
    siguiente_id += 1
    return id_agregado

def marcar_tarea_completada(id_tarea: int) -> bool:
    if id_tarea in tareas:
        tareas[id_tarea]["estado"] = "Completada"
        return True
    return False

def mostrar_tareas():
    print("\n-LISTA DE TAREAS-")
    if not tareas:
        print("No hay tareas para mostrar.")
        return
    for id_t, info in tareas.items():
        print(f"ID: {id_t} | Estado: {info['estado']:<10} | Tarea: {info['descripcion']}")
    print("-\n")

def eliminar_tarea(id_tarea: int) -> bool:
    if id_tarea in tareas:
        tareas.pop(id_tarea)
        return True
    else:
        return False

if __name__ == "__main__":
    id1 = agregar_tarea("Estudiar para el examen de cálculo")
    id2 = agregar_tarea("Hacer las compras del mes en el D1")
    id3 = agregar_tarea("Pagar las facturas de la casa")
    print(f"Se agregó la tarea con ID: {id1}")
    print(f"Se agregó la tarea con ID: {id2}")
    print(f"Se agregó la tarea con ID: {id3}")
    
    mostrar_tareas()
    print("Marcando la tarea 2 como completada...")
    if marcar_tarea_completada(2):
        print("¡Tarea 2 actualizada con éxito!")
    else:
        print("Error: No se encontró la tarea 2.")
   
    mostrar_tareas()
    print("Eliminando la tarea 1.")
    if eliminar_tarea(1):
        print("¡Tarea 1 eliminada!")
    else:
        print("Error: No se encontró la tarea 1.")

    mostrar_tareas()
    print("Intentando eliminar la tarea 4...no existe esta tarea)")
    if not eliminar_tarea(4):
        print("La tarea 4 no se encontró.")