from constantes import (MAPA_COCINA, TAMANO_CASILLA, SPRITE_SUELO, SUELO,
                        ALTO_TABLERO_COMANDAS, NUM_FILAS, NUM_COLUMNAS,
                        PARED, PILA_PLATOS, BASURA, ENTREGA, ENCIMERA, PASO,
                        TABLA, BATIDORA, SARTEN,
                        CAJON_TOMATE, CAJON_PATATA, CAJON_CEBOLLA,
                        CAJON_HUEVO, CAJON_CHORIZO)
from estacion import (Estacion, Pared, Cajon, PilaPlatos, Basura, Entrega,
                      Superficie, Tabla, Batidora, Sarten)
import pyxel

# Qué clase se crea para cada código del mapa
CLASES_ESTACIONES = {
    PARED: Pared,
    PILA_PLATOS: PilaPlatos,
    BASURA: Basura,
    ENTREGA: Entrega,
    ENCIMERA: Superficie,
    PASO: Superficie,
    TABLA: Tabla,
    BATIDORA: Batidora,
    SARTEN: Sarten,
    CAJON_TOMATE: Cajon,
    CAJON_PATATA: Cajon,
    CAJON_CEBOLLA: Cajon,
    CAJON_HUEVO: Cajon,
    CAJON_CHORIZO: Cajon,
}


class Cocina:
    """ La cuadrícula de la cocina: None en el suelo y una Estacion
    (de la clase que corresponda) en el resto de casillas """
    def __init__(self):
        self.__cuadricula = []

        for fila in MAPA_COCINA:
            lista = []
            for elemento in fila:
                if elemento == SUELO:
                    lista.append(None)
                else:
                    clase = CLASES_ESTACIONES.get(elemento, Estacion)
                    estacion = clase(elemento)
                    lista.append(estacion)
            self.__cuadricula.append(lista)

    @property
    def cuadricula(self) -> list:
        return self.__cuadricula

    def dibujar(self):
        posicion_fila = 0
        for fila in self.__cuadricula:
            posicion_columna = 0
            for elemento in fila:
                x = posicion_columna * TAMANO_CASILLA
                y = ALTO_TABLERO_COMANDAS + posicion_fila * TAMANO_CASILLA
                if elemento is None:
                    pyxel.blt(x, y, *SPRITE_SUELO)
                else:
                    elemento.dibujar(x, y)
                posicion_columna = posicion_columna + 1
            posicion_fila = posicion_fila + 1

    def es_suelo(self, x: int, y: int) -> bool:
        columna = x // TAMANO_CASILLA
        fila = (y - ALTO_TABLERO_COMANDAS) // TAMANO_CASILLA
        if 0 <= fila < NUM_FILAS and 0 <= columna < NUM_COLUMNAS:
            return self.cuadricula[fila][columna] is None
        else:
            return False

    def estacion_en(self, x: int, y: int):
        """ Devuelve la estación que hay en ese píxel, o None """
        columna = x // TAMANO_CASILLA
        fila = (y - ALTO_TABLERO_COMANDAS) // TAMANO_CASILLA
        if 0 <= fila < NUM_FILAS and 0 <= columna < NUM_COLUMNAS:
            return self.cuadricula[fila][columna]
        else:
            return None

    def actualizar(self):
        """ Se llama en cada fotograma: actualiza todas las estaciones """
        for fila in self.__cuadricula:
            for estacion in fila:
                if estacion is not None:
                    estacion.actualizar()

    def reponer_platos(self):
        """ Al empezar un nivel, la pila de platos vuelve a estar llena """
        for fila in self.__cuadricula:
            for estacion in fila:
                if isinstance(estacion, PilaPlatos):
                    estacion.platos_restantes = MAX_PLATOS