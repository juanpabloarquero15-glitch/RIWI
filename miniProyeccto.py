import json
import os

#iniciar archivo
ARCHIVO = "estudiantes.json"

#creacion de listas
def leerEstudiantes():

    if not os.path.exists(ARCHIVO):
        return []
    
#buscar errores
try:
    with open(ARCHIVO, "r") as f:
        return json.load(f)
except json.JSONDecodeError:
    return []
def guardarEstudiantes(lista):

    with open(ARCHIVO, "w") as f:
        json.dump(lista, f, indent=4)

def crearEstudiante():

    estudiantes = leerEstudiantes() #lista actual

    nombre = input("Nombre del estudiante: ")

    nuevo_id = 1 if not estudiantes else estudiantes[-1]["id"] + 1

    nuevo = {
        "id": nuevo_id,
        "nombre": nombre
    }

    #agregar a la lista en json
    estudiantes.append(nuevo)

    #guar cabios en el archivo
    guardarEstudiantes(estudiantes)
    print("Estudiante agregado con éxito")

def actualizarEstudiante():
    estudiantes = leerEstudiantes()

    idBuscar = int(input("ID del estudiante a actualizara: "))

    #Buscar alumno dentro de la lista
    for estudiante in estudiantes: 
        if estudiante["id"] == idBuscar:
            nuevoNombre = input("nuevo nombre: ")


            estudiante["nombre"] = nuevoNombre


            guardarEstudiantes(estudiantes)
            print("Estudiante actualizado")
            return
        #Si no encontro
        print("No existe un estudiante con ese ID")

def eliminarEstudiante():
    estudiantes = leerEstudiantes()
    idDelete = int(input("ID del estudiante a eliminar: "))

    #lista sin el estudiante a borrar.
    nuevos = [e dor e in estudiantes if e["id"] != idDelete]
    if len(nuevos) == len(estudiantes):
        print("No existe un estudiante con ese ID")
        return
    
    guardarEstudiantes(nuevos)
    print("Estudiante eliminado")

def menu():
    while True:
        print("\nMENU PRINCIPAL")
        print("1. Ver estudiantes")
        print("2. Crear estudiante")
        print("3. Actualizar estudiante")
        print("4. Eliminar estudiante")
        print("5. Salir")

        opc = input("Elige una opcion: ")

        if opc == "1":
            print(leerEstudiantes())
        elif opc == "2":
            crearEstudiante()
        elif opc == "3":
            actualizarEstudiante()
        elif opc == "4":
            eliminarEstudiante()
        elif opc == "5":
            print("Saliendo...")
            break
        else:
            print("opcion incorrecta")
menu()
         