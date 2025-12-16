"""
Disponemos de:
Una lista de colores colores = ['amarillo', 'azul', 'verde', 'rojo']
Una lista de diccionarios de usuarios usuarios = [{'Nombre':'Josep'}, {'Nombre':'Claudio'}, {'Nombre':'Isabel'}, {'Nombre':'Sheila'}]
Vamos a desarrollar un menú, que nos permita estas acciones:

Añadir colores a la lista.
Comprobar que no existe y añadir a la lista.
Recuerda tener en cuenta la mayúscula y minúscula (solo insertar en la lista en minúscula).
No salir de "añadir colores", sin añadir un color.
Mostrar listado de colores.
Ordenar listado de colores alfabéticamente.
Añadir usuarios
Cada vez que se añade un usuario, hay que agregar un color a la lista si no hay suficientes para repartir entre los usuarios.
Asignar colores a cada usuario de manera aleatoria.
No repetir color en ningún jugador.
El color debe ser almacenado en el diccionario de cada jugador, añadiendo la clave 'Color'.
Mostrar el resultado de la asignación de color en cada jugador.
Eliminar usuarios (sin modificar el orden de la lista original, avisar por pantalla para que seleccionen el índice a borrar y eliminar el índice seleccionado de la lista original, no se debe salir de "eliminar usuario" sin eliminar un usuario, aunque tecleen mal por pantalla controlando las excepciones).
Mostrar los usuarios por orden alfabético.
No modificar el orden de la lista original.
Avisar por pantalla para seleccionar el índice a borrar de la lista.
Eliminar de la lista original el índice seleccionado.
No salir de "eliminar usuario" sin eliminar un usuario, aunque tecleen mal por pantalla; es decir, controlando las excepciones.
Mostrar usuarios, solo el Nombre.
Salir.
Despídete del usuario al salir.
"""
import random

colores = ['amarillo', 'azul', 'verde', 'rojo']
usuarios = [{'Nombre':'Josep'}, {'Nombre':'Claudio'}, {'Nombre':'Isabel'}, {'Nombre':'Sheila'}]
print("Bienvenido al menu.")
def anadir_color():
    while True:
        color=input("introduce un color:").strip().lower()
        if color =="":
            print("añade un color")
            continue
        if color in colores:
            print("el color ya esta en la lista")
        else:
            colores.append(color)
            print(f"el color '{color}' ha sido añadido")
            break
def mostrar_colores():
    for color in colores:
        print(color)

def ordenar_colores():
    colores.sort()
    print("colores ordenados alfabeticamente.")

def anadir_usuario():
    nombre = input("introduce el nombre del usuario: ")
    if nombre:
        usuarios.append({'Nombre': nombre})
        while len(colores) < len(usuarios):
            print("no hay suficientes colores. Debes añadir uno nuevo:")
            anadir_color()
        print(f"Usuario '{nombre}' añadido.")
    else:
        print("Nombre no valido.")
        anadir_usuario()

def asignar_colores():
    if len(usuarios) > len(colores):
        print("no hay suficientes colores para todos los usuarios")
        return
    copia_colores = colores.copy()
    random.shuffle(copia_colores)
    for i , usuario in enumerate(usuarios):
        usuario['color'] = copia_colores[i]
        print(f'nombre:{usuario['Nombre']} - color: {usuario['color']}')

def eliminar_usuario():
    while True:
        print("\nusuarios actuales:")
        for i , usuario in enumerate(usuarios):
            print(f"{i}. {usuario['Nombre']}")
        try:
            numero =int(input("indroduce el numero del usuario a eliminar"))
            if 0 <= numero < len(usuarios):
                eliminar = usuarios.pop(numero)
                print(f"usuario '{eliminar['Nombre']}' eliminado")
                break
            else:
                print("el numero no corresponde a ningun usuario")
        except ValueError:
            print("entrada no valida.Introduce un numero")
    print("\nusuarios ordenados ")
    for usuario_ordenado in sorted(usuarios, key=lambda x:x['Nombre'].lower()):
        print(usuario_ordenado['Nombre'])

def mostrar_usuarios():
    for usuario in usuarios:
        print(usuario['Nombre'])

while True :
    opcion = input("seleciona una opcion:\n1. Añadir colores a la lista.\n2. Mostrar listado de colores.\n3. Ordenar listado de colores alfabéticamente.\n4. Añadir usuarios\n5. Asignar colores a cada usuario de manera aleatoria.\n6. Eliminar usuarios. \n7. Mostrar los usuarios. \n8. Salir.\n")
    if opcion=="1":
        anadir_color()
    elif opcion=="2":
        mostrar_colores()
    elif opcion=="3":
        ordenar_colores()
    elif opcion=="4":
        anadir_usuario()
    elif opcion=="5":
        asignar_colores()
    elif opcion=="6":
        eliminar_usuario()
    elif opcion=="7":
        mostrar_usuarios()
    elif opcion=="8":
        print("adios usuario.")
        break
    else:
        print("opcion no valida.")
