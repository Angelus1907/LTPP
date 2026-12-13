"""Práctica 2 de LTPP: Hundir la Flota sin definir clases."""

import random

TAMANO = 10
LETRAS = "ABCDEFGHIJ"
FLOTA = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


def crear_tablero():
    return [["-" for _ in range(TAMANO)] for _ in range(TAMANO)]


def mostrar_tablero(tablero, titulo):
    print("\n" + titulo)
    print("    " + " ".join(LETRAS))
    for fila in range(TAMANO):
        print(f"{fila + 1:>2}: " + " ".join(tablero[fila]))


def coord_a_pos(coordenada):
    coordenada = coordenada.strip().upper()
    if len(coordenada) < 2 or coordenada[0] not in LETRAS:
        return None

    texto_fila = coordenada[1:]
    if not texto_fila.isdigit():
        return None

    fila = int(texto_fila) - 1
    columna = LETRAS.index(coordenada[0])
    if 0 <= fila < TAMANO:
        return fila, columna
    return None


def pos_a_coord(fila, columna):
    return LETRAS[columna] + str(fila + 1)


def celdas_barco(fila, columna, longitud, vertical):
    celdas = []
    for desplazamiento in range(longitud):
        if vertical:
            celdas.append((fila + desplazamiento, columna))
        else:
            celdas.append((fila, columna + desplazamiento))
    return celdas


def puede_colocarse(tablero, celdas):
    for fila, columna in celdas:
        if not (0 <= fila < TAMANO and 0 <= columna < TAMANO):
            return False

        for i in range(max(0, fila - 1), min(TAMANO, fila + 2)):
            for j in range(max(0, columna - 1), min(TAMANO, columna + 2)):
                if tablero[i][j] != "-":
                    return False
    return True


def colocar_flota_aleatoria():
    tablero = crear_tablero()
    barcos = {}

    for identificador, longitud in enumerate(FLOTA):
        colocado = False
        while not colocado:
            vertical = random.randint(0, 1) == 1
            if vertical:
                fila = random.randint(0, TAMANO - longitud)
                columna = random.randint(0, TAMANO - 1)
            else:
                fila = random.randint(0, TAMANO - 1)
                columna = random.randint(0, TAMANO - longitud)

            celdas = celdas_barco(fila, columna, longitud, vertical)
            if puede_colocarse(tablero, celdas):
                barcos[identificador] = set(celdas)
                for i, j in celdas:
                    tablero[i][j] = identificador
                colocado = True

    return tablero, barcos


def tablero_visible(tablero):
    resultado = crear_tablero()
    for i in range(TAMANO):
        for j in range(TAMANO):
            if isinstance(tablero[i][j], int):
                resultado[i][j] = "O"
            else:
                resultado[i][j] = tablero[i][j]
    return resultado


def disparar(tablero, barcos, fila, columna):
    contenido = tablero[fila][columna]

    if contenido == "+" or contenido == "X":
        return "repetido"

    if contenido == "-":
        tablero[fila][columna] = "+"
        return "agua"

    identificador = contenido
    tablero[fila][columna] = "X"
    barcos[identificador].remove((fila, columna))

    if len(barcos[identificador]) == 0:
        return "hundido"
    return "tocado"


def quedan_barcos(barcos):
    for celdas_pendientes in barcos.values():
        if len(celdas_pendientes) > 0:
            return True
    return False


def vecinos(fila, columna):
    candidatos = [
        (fila - 1, columna),
        (fila + 1, columna),
        (fila, columna - 1),
        (fila, columna + 1),
    ]
    return [(i, j) for i, j in candidatos
            if 0 <= i < TAMANO and 0 <= j < TAMANO]


def elegir_disparo_ordenador(pendientes, objetivos):
    while objetivos:
        posicion = objetivos.pop(0)
        if posicion in pendientes:
            pendientes.remove(posicion)
            return posicion

    indice = random.randint(0, len(pendientes) - 1)
    return pendientes.pop(indice)


def pedir_resultado_ordenador():
    while True:
        resultado = input(
            "¿Resultado de mi disparo? (A: agua, T: tocado, H: hundido): "
        ).strip().upper()
        if resultado in ("A", "T", "H"):
            return resultado
        print("Escribe solamente A, T o H.")


def jugar():
    print("¡Bienvenido a Hundir la Flota!")
    print("Voy a distribuir mis barcos...")

    tablero_ordenador, barcos_ordenador = colocar_flota_aleatoria()
    disparos_usuario = crear_tablero()
    disparos_ordenador = crear_tablero()
    pendientes = [(i, j) for i in range(TAMANO) for j in range(TAMANO)]
    objetivos = []
    impactos_ordenador = 0

    print("Ya está. Podemos empezar.")

    while quedan_barcos(barcos_ordenador) and impactos_ordenador < 20:
        # Se muestra la flota del ordenador porque el enunciado lo exige para corregir.
        mostrar_tablero(tablero_visible(tablero_ordenador), "TABLERO DEL ORDENADOR")
        mostrar_tablero(disparos_usuario, "TUS DISPAROS (+ agua, X tocado)")

        posicion = None
        while posicion is None:
            jugada = input("Introduce tu jugada (ej. A5): ")
            posicion = coord_a_pos(jugada)
            if posicion is None:
                print("Coordenada incorrecta. Usa una letra A-J y un número 1-10.")
            elif disparos_usuario[posicion[0]][posicion[1]] != "-":
                print("Ya habías disparado en esa casilla.")
                posicion = None

        fila, columna = posicion
        resultado = disparar(tablero_ordenador, barcos_ordenador, fila, columna)

        if resultado == "agua":
            disparos_usuario[fila][columna] = "+"
            print("Agua. Has fallado.")
        elif resultado == "tocado":
            disparos_usuario[fila][columna] = "X"
            print("¡Tocado!")
        else:
            disparos_usuario[fila][columna] = "X"
            print("¡Tocado y hundido!")

        if not quedan_barcos(barcos_ordenador):
            print("¡Has ganado! Has hundido toda la flota del ordenador.")
            break

        fila_ia, columna_ia = elegir_disparo_ordenador(pendientes, objetivos)
        print("Ahora tiro yo:", pos_a_coord(fila_ia, columna_ia))
        resultado_ia = pedir_resultado_ordenador()

        if resultado_ia == "A":
            disparos_ordenador[fila_ia][columna_ia] = "+"
        else:
            disparos_ordenador[fila_ia][columna_ia] = "X"
            impactos_ordenador += 1
            if resultado_ia == "T":
                for vecino in vecinos(fila_ia, columna_ia):
                    if vecino in pendientes and vecino not in objetivos:
                        objetivos.append(vecino)
            else:
                objetivos = []

        mostrar_tablero(disparos_ordenador, "DISPAROS DEL ORDENADOR")

        if impactos_ordenador >= 20:
            print("Ha ganado el ordenador: ha alcanzado las 20 casillas de tu flota.")


if __name__ == "__main__":
    jugar()
