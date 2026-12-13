import pyxel
from constantes import (SPRITE_PLATO_VACIO, SPRITE_PLATO_GAZPACHO,
                        SPRITE_PLATO_TORTILLA, SPRITE_PLATO_HUEVOS_ROTOS,
                        GAZPACHO, TORTILLA, HUEVOS_ROTOS, COLOR_TRANSPARENTE)


class Plato:
    """ Un plato. Puede estar vacío, llevar ingredientes sueltos
    o una preparación terminada (gazpacho, tortilla, huevos rotos). """
    def __init__(self):
        self.__ingredientes = []
        self.preparacion = None      # None o el nombre de una receta

    @property
    def ingredientes(self) -> list:
        return self.__ingredientes

    @property
    def vacio(self) -> bool:
        return len(self.__ingredientes) == 0 and self.preparacion is None

    def anadir(self, ingrediente):
        self.__ingredientes.append(ingrediente)

    def vaciar(self) -> list:
        """ Saca todos los ingredientes y los devuelve """
        sacados = self.__ingredientes
        self.__ingredientes = []
        self.preparacion = None
        return sacados

    @property
    def imagen(self) -> tuple:
        """ La imagen depende de la preparación que tenga el plato """
        sprites = {
            GAZPACHO: SPRITE_PLATO_GAZPACHO,
            TORTILLA: SPRITE_PLATO_TORTILLA,
            HUEVOS_ROTOS: SPRITE_PLATO_HUEVOS_ROTOS,
        }
        if self.preparacion in sprites:
            return sprites[self.preparacion]
        else:
            return SPRITE_PLATO_VACIO

    def dibujar(self, x: int, y: int):
        """ Dibuja el plato y, si lleva ingredientes sueltos, el último encima """
        pyxel.blt(x, y, *self.imagen, COLOR_TRANSPARENTE)
        if self.preparacion is None and len(self.__ingredientes) > 0:
            ultimo = self.__ingredientes[-1]
            pyxel.blt(x, y, *ultimo.imagen, COLOR_TRANSPARENTE, scale = 0.6)