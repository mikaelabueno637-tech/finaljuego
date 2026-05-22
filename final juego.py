import random

opciones = ["piedra", "papel", "tijera"]

print(" m BIENVENIDO AL JUEGO: PIEDRA, PAPEL O TIJERA ")

puntaje_jugador = 0
puntaje_cpu = 0
rondas = 0

while True:
    print("\nOpciones: piedra, papel, tijera o salir")
    jugador = input(" Elige tu jugada: ").lower()

    if jugador == "salir":
        print("\n Gracias por jugar")
        break

    if jugador not in opciones:
        print("Opción inválida, intenta de nuevo")
        continue

    cpu = random.choice(opciones)
    print(f" La CPU eligió: {cpu}")

    rondas += 1

    if jugador == cpu:
        print(" Empate")
    elif (jugador == "piedra" and cpu == "tijera") or \
         (jugador == "papel" and cpu == "piedra") or \
         (jugador == "tijera" and cpu == "papel"):
        print(" ¡Ganaste esta ronda!")
        puntaje_jugador += 1
    else:
        print(" Perdiste esta ronda")
        puntaje_cpu += 1

    print(f"\n Puntaje actual:")
    print(f" Jugador: {puntaje_jugador}")
    print(f" CPU: {puntaje_cpu}")
    print(f" Rondas jugadas: {rondas}")

    continuar = input("\n¿Quieres jugar otra ronda? (si/no): ").lower()
    if continuar != "si":
        print("\n Juego terminado")
        break

print("\nRESULTADO FINAL")
print(f" Jugador: {puntaje_jugador}")
print(f" CPU: {puntaje_cpu}")

if puntaje_jugador > puntaje_cpu:
    print(" ¡Felicidades! Ganaste el juego")
elif puntaje_jugador < puntaje_cpu:
    print(" La CPU ganó el juego")
else:
    print(" El juego terminó en empate")

# comentario
# agregar estructura base del juego piedra  papel o tijera  