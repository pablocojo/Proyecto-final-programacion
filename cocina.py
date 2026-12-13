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
    def __init__(self, recetas: list, tablero: "TableroComandas"):
        """ :param recetas: lista de objetos Receta; la necesitan los aparatos
        :param tablero: el tablero de comandas; lo necesita la entrega """
        self.__recetas = recetas
        self.__tablero = tablero
        self.__cuadricula = []

        for fila in MAPA_COCINA:
            lista = []
            for codigo in fila:
                lista.append(self.__crear_estacion(codigo))
            self.__cuadricula.append(lista)

    @property
    def recetas(self) -> list:
        return self.__recetas
    @property
    def tablero(self) -> "TableroComandas":
        return self.__tablero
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
        
    
    def __crear_estacion(self, codigo: str):
        """ Devuelve la estación que corresponde a un código del mapa,
        o None si es suelo. Los aparatos necesitan además las recetas. """
        if codigo == SUELO:
            return None
        elif codigo == BATIDORA:
            return Batidora(codigo, self.__recetas)
        elif codigo == SARTEN:
            return Sarten(codigo, self.__recetas)
        elif codigo == TABLA:
            return Tabla(codigo)
        elif codigo == ENCIMERA or codigo == PASO:
            return Superficie(codigo)
        elif codigo in (CAJON_TOMATE, CAJON_PATATA, CAJON_CEBOLLA,
                        CAJON_HUEVO, CAJON_CHORIZO):
            return Cajon(codigo)
        elif codigo == PILA_PLATOS:
            return PilaPlatos(codigo)
        elif codigo == BASURA:
            return Basura(codigo)
        elif codigo == ENTREGA:
            return Entrega(codigo, self.__tablero)
        elif codigo == PARED:
            return Pared(codigo)
        else:
            # Fregadero y retorno (ciclo de platos, opcional): de momento es una estación que no hace nada
            return Estacion(codigo)    

    def actualizar(self):
        """ Se llama en cada fotograma: actualiza todas las estaciones """
        for fila in self.__cuadricula:
            for estacion in fila:
                if estacion is not None:
                    estacion.actualizar()


