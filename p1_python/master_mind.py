"""Práctica 1 de LTPP: MasterMind sin utilizar split()."""

import random


def generar_solucion(tamano=5, minimo=1, maximo=10):
    """Genera la lista secreta."""
    solucion = []
    while len(solucion) < tamano:
        solucion.append(random.randint(minimo, maximo))
    return solucion


def convertir_entrada(texto):
    """Extrae enteros de un texto recorriéndolo carácter a carácter."""
    numeros = []
    numero_actual = ""

    for caracter in texto:
        if caracter.isdigit():
            numero_actual += caracter
        elif numero_actual != "":
            numeros.append(int(numero_actual))
            numero_actual = ""

    if numero_actual != "":
        numeros.append(int(numero_actual))

    return numeros


def comprobar_intento(solucion, intento):
    """Devuelve 1 por cada coincidencia exacta y 0 por cada fallo."""
    respuesta = []
    for posicion in range(len(solucion)):
        if solucion[posicion] == intento[posicion]:
            respuesta.append(1)
        else:
            respuesta.append(0)
    return respuesta


def jugar(max_intentos=10):
    solucion = generar_solucion()
    intentos = 0

    print("Hola campeón. Vamos a jugar.")
    print("He elegido 5 números entre 1 y 10.")
    print("Escribe 'respuestas' para ver la solución o 'salir' para terminar.")

    while intentos < max_intentos:
        entrada = input("Adivínala: ").strip().lower()

        if entrada == "respuestas":
            print("--- La solución es", solucion)
            continue

        if entrada == "salir":
            print("Partida terminada.")
            return

        intento = convertir_entrada(entrada)

        if len(intento) != 5:
            print("Debes introducir exactamente 5 números.")
            continue

        if any(numero < 1 or numero > 10 for numero in intento):
            print("Todos los números deben estar entre 1 y 10.")
            continue

        intentos += 1
        respuesta = comprobar_intento(solucion, intento)

        if respuesta == [1, 1, 1, 1, 1]:
            print("¡Muy bien! Ganaste. Has usado", intentos, "intentos.")
            return

        print("Mi respuesta es:", respuesta)
        print("Te quedan", max_intentos - intentos, "intentos.")

    print("Ganó la IA. La solución era", solucion)


if __name__ == "__main__":
    jugar()
