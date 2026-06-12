# =========================================
# JUEGO: PIEDRA, PAPEL O TIJERA
# Autor: Mikaela
# Lenguaje: Python
# Programa para Visual Studio Code
# =========================================

import random

# Lista de opciones del juego
opciones = ["piedra", "papel", "tijera"]

# Variables para guardar puntajes
puntaje_jugador = 0
puntaje_cpu = 0
rondas = 0

# =========================================
# FUNCIÓN PARA VERIFICAR QUIÉN GANA
# =========================================
def verificar_ganador(jugador, cpu):

    # Si ambos eligen lo mismo
    if jugador == cpu:
        return "empate"

    # Condiciones para ganar
    elif (jugador == "piedra" and cpu == "tijera") or \
         (jugador == "papel" and cpu == "piedra") or \
         (jugador == "tijera" and cpu == "papel"):
        return "jugador"

    # Si no gana el jugador, gana la CPU
    else:
        return "cpu"

# =========================================
# MENSAJE DE BIENVENIDA
# =========================================
print("====================================")
print(" PIEDRA, PAPEL O TIJERA ")
print("====================================")

# =========================================
# BUCLE PRINCIPAL DEL JUEGO
# =========================================
while True:

    print("\nOpciones disponibles:")
    print("piedra")
    print("papel")
    print("tijera")
    print("salir")

    # Pedir jugada al usuario
    jugador = input("\nElige tu jugada: ").lower()

    # Opción para salir
    if jugador == "salir":
        print("\n Gracias por jugar")
        break

    # Validar opción correcta
    if jugador not in opciones:
        print("Opción inválida")
        continue

    # La computadora elige aleatoriamente
    cpu = random.choice(opciones)

    print(f"\n La CPU eligió: {cpu}")

    # Contador de rondas
    rondas += 1

    # Llamar función para saber quién ganó
    resultado = verificar_ganador(jugador, cpu)

    # Mostrar resultado de la ronda
    if resultado == "empate":
        print("Empate")

    elif resultado == "jugador":
        print("¡Ganaste esta ronda!")
        puntaje_jugador += 1

    else:
        print("Perdiste esta ronda")
        puntaje_cpu += 1

    # Mostrar puntajes actuales
    print("\n========== PUNTAJE ==========")
    print(f"Jugador: {puntaje_jugador}")
    print(f" CPU: {puntaje_cpu}")
    print(f" Rondas jugadas: {rondas}")

    # Preguntar si quiere continuar
    continuar = input("\n¿Quieres jugar otra ronda? (si/no): ").lower()

    if continuar != "si":
        print("\n Juego terminado")
        break

# =========================================
# RESULTADO FINAL
# =========================================
print("\n====================================")
print(" RESULTADO FINAL ")
print("====================================")

print(f" Jugador: {puntaje_jugador}")
print(f" CPU: {puntaje_cpu}")

# Verificar ganador final
if puntaje_jugador > puntaje_cpu:
    print("\n ¡Felicidades! Ganaste el juego")

elif puntaje_jugador < puntaje_cpu:
    print("\n La CPU ganó el juego")

else:
    print("\n El juego terminó en empate")
#mica trabaja no duermas
#hay que terminar