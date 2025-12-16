"""
Estáis jugando una partida de dardos y necesitas hacer un pequeño programa, no solo para contar los puntos; sino, además, para evaluar si alguien ha ganado o no.
Sois los mismos 4 jugadores del dominó del ejercicio 4 de autoevaluación, por lo que puedes basarte 'más o menos' en la estructura de ese ejercicio... 
pero aquí las reglas cambian:
A nivel funcional:
-Todos partís con una puntuación inicial de 121 puntos.
-En cada ronda, tiráis 3 dardos y conseguís una puntuación que será la suma de esas 3 tiradas.
-Esa puntuación total de la ronda, se restará a los puntos iniciales de cada uno. A partir de ahí, la puntuación de cada ronda será restada a la puntuación 
de cada jugador.
-Gana quien llegue a 0 o que incluso se meta en números negativos.
-Para que no se eternice el juego, váis a jugar solo 3 rondas.
-Una vez que alguien llegue a 0 puntos a puntos negativos, se acaba la partida.
-Puede haber más de un ganador si varios jugadores cumplen las condiciones para ganar.
-El programa ha de decir en qué ronda ha habido un ganador o si, por el contrario, tras la finalización de las tres rondas, nadie ha conseguido llegar a
0 puntos o menos.
A nivel técnico:
-Utiliza un tipo de datos que pueda almacenar al menos dos valores para cada jugador.
-Pide por pantalla nombres y puntuación.
-Utiliza el bucle if/else como ya se ha visto en algún ejemplo. Conforme avances podrás ir refinando el código con otros bucles y funciones.
"""
# Definición de los jugadores y sus puntos iniciales
jugador1 = [input("Introduce el nombre del jugador 1: "), 121]
jugador2 = [input("Introduce el nombre del jugador 2: "), 121]
jugador3 = [input("Introduce el nombre del jugador 3: "), 121]
jugador4 = [input("Introduce el nombre del jugador 4: "), 121]
print("Jugadores: \n", jugador1[0], jugador2[0], jugador3[0], jugador4[0])

num_rondas = 3
ganadores = []

while num_rondas > 0:
    if ganadores:
        print("\nYa hay ganadores, la partida ha terminado.")
        break
    print(f"\nRonda {4 - num_rondas}:")

    # Tiradas de dardos para cada jugador
    for jugador in [jugador1, jugador2, jugador3, jugador4]:
        tirada1 = int(input(f"{jugador[0]}, introduce la puntuación del primer dardo: "))
        tirada2 = int(input(f"{jugador[0]}, introduce la puntuación del segundo dardo: "))
        tirada3 = int(input(f"{jugador[0]}, introduce la puntuación del tercer dardo: "))
            
        puntuacion_ronda = tirada1 + tirada2 + tirada3
        jugador[1] -= puntuacion_ronda
            
        print(f"{jugador[0]} ha tirado {tirada1}, {tirada2}, {tirada3} y su puntuación total es ahora {jugador[1]} puntos.")
            
        # Comprobar si el jugador ha ganado
        if jugador[1] <= 0 and jugador[0] not in ganadores:
            ganadores.append(jugador[0])
            print(f"¡{jugador[0]} ha ganado en la ronda {4 - num_rondas}!")
    
    num_rondas -= 1

# Evaluar el resultado final
if ganadores:
    print("\nGanadores:")
    for ganador in ganadores:
        print(f"- {ganador}")
    print(f"La partida ha terminado tras {3 - num_rondas} rondas.")
else:
    print("\nNo ha habido ganadores tras las tres rondas.")
