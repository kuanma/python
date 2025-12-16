"""
Tenemos una gran base de datos de fuente abierta sobre datos futbolísticos en Openfootball. Hay datos en varios formatos, 
como txt o json. Vamos a optar por trabajar con los ficheros con extensión json.

Concretamente, vamos a usar la información sobre los grupos de la fase eliminatoria del pasado mundial 2022, 
disponible en la url:

https://raw.githubusercontent.com/openfootball/worldcup.json/refs/heads/master/2022/worldcup.groups.json


Vamos a realizar un programa que contenga un menú con 4 opciones:

Que nos diga el número de equipos participantes
Que nos diga el número de grupos participantes
Que el usuario pueda consultar si un equipo participó en el mundial. Hay que tener en cuenta que, dada la naturaleza de 
    la fuente de datos, el nombre del país deberá introducirse en inglés
Salir
Si el usuario introduce un número de opción de menú que no está contemplada, deberá salir un mensaje advirtiéndolo.
"""

import json
import requests
url="https://raw.githubusercontent.com/openfootball/worldcup.json/refs/heads/master/2022/worldcup.groups.json"

def obtener_datos(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print("Error al obtener los datos")
        return None

def contar_equipos(datos):
    equipos = set()
    for grupo in datos['groups']:
        for equipo in grupo['teams']:
            equipos.add(equipo)
    return len(equipos)

def contar_grupos(datos):
    return len(datos['groups'])

def verificar_equipo(datos, equipo):
    for grupo in datos['groups']:
        for equipo_grupo in grupo['teams']:
            if equipo_grupo.lower() == equipo.lower():
                return True
    return False

data=obtener_datos(url)

while True:
    print("\nMenú:")
    print("1.Número de equipos participantes")
    print("2.Número de grupos participantes")
    print("3.Consultar si un equipo participó en el mundial")
    print("4.Salir")

    opcion = input("Seleccione una opción (1-4):")

    if opcion == '1':
        num_equipos = contar_equipos(data)
        print(f"Número de equipos participantes: {num_equipos}")
    elif opcion == '2':
        num_grupos = contar_grupos(data)
        print(f"Número de grupos participantes: {num_grupos}")
    elif opcion == '3':
        equipo = input("Ingrese el nombre del equipo en inglés: ")
        if verificar_equipo(data, equipo):
            print(f"El equipo {equipo} participó en el mundial.")
        else:
            print(f"El equipo {equipo} no participó en el mundial.")
    elif opcion == '4':
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida, así que saliendo del programa.")
        break