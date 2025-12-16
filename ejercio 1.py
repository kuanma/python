""""
Tarea 3: Diseñar un pequeño código en Python 3 que utilice control de flujo condicional e iterativo para simular un proceso de validación 
de usuarios basado en una lista predefinida de nombres.
Aqui solo voy a poner el codigo en el word, alli explicare porque he hecho cada cosa
Codigo realizado por; Juanma Perez Maza
"""
usuarios_validos = ["pepe","juanma"]
intentos_maximos = 3
intentos = 0
print("=== Sistema de Validación de Usuarios ===")
while intentos < intentos_maximos:
    usuario = input("Ingresa tu nombre de usuario: ")
    if usuario in usuarios_validos:
        print(f"Bienvenido/a, {usuario}!")
        break
    else:
        print("Usuario no válido. Intenta de nuevo.")
        intentos += 1
print("Has excedido el número de intentos. Acceso denegado.")