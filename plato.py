import pyxel
from constantes import (SPRITE_PLATO_VACIO, SPRITE_PLATO_DE_RECETA,
                        NOMBRES_RECETAS, COLOR_TRANSPARENTE)


class Plato:
    """ Un plato. Puede estar vacío, llevar ingredientes sueltos
    o una preparación terminada (gazpacho, tortilla, huevos rotos). """
    def __init__(self):
        """ Crea un plato vacío: sin ingredientes ni preparación. """
        self.__ingredientes = []
        self.preparacion = None      # None o el nombre de una receta

    @property
    def ingredientes(self) -> list:
        return self.__ingredientes
    @property
    def preparacion(self) -> str:
        """ El nombre de la receta que lleva el plato, o None """
        return self.__preparacion
    @property
    def vacio(self) -> bool:
        return len(self.__ingredientes) == 0 and self.preparacion is None

    def anadir(self, ingrediente):
        """ Añade un ingrediente a los que lleva el plato.
        :param ingrediente: un objeto Ingrediente """
        self.__ingredientes.append(ingrediente)

    

    def vaciar(self) -> list:
        """quita todo lo del plato, también la preparación, y devuelve los ingredientes.
        Quien no quiera perder la preparación tiene que comprobarlo antes. """
        sacados = self.__ingredientes
        self.__ingredientes = []
        self.__preparacion = None
        return sacados

    @property
    def imagen(self) -> tuple:
        """ La imagen depende de la preparación que tenga el plato """
        if self.__preparacion is not None:
            return SPRITE_PLATO_DE_RECETA[self.__preparacion]
        else:
            return SPRITE_PLATO_VACIO

    @preparacion.setter
    def preparacion(self, preparacion: str):
        if preparacion is not None and preparacion not in NOMBRES_RECETAS:
            raise ValueError("Preparación no válida: " + str(preparacion))
        else:
            self.__preparacion = preparacion

    def dibujar(self, x: int, y: int):
        """ Dibuja el plato y, si lleva ingredientes sueltos, hasta cuatro en pequeño encima """
        pyxel.blt(x, y, *self.imagen, COLOR_TRANSPARENTE)
        if self.__preparacion is None:
            for i in range(min(len(self.__ingredientes), 4)):
                columna = i % 2
                fila = i // 2
                self.__ingredientes[i].dibujar_mini(x + columna * 8, y + fila * 8)