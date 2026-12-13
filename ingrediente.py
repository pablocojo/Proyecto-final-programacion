import pyxel
from constantes import (INGREDIENTES, INGREDIENTES_A_CORTAR,
                        ENTERO, CORTADO, CRUDO, ESTADO_CORTE, ESTADO_COCCION,
                        TRITURADO, COCINADO,
                        SPRITE_COCINADO, SPRITE_TRITURADO,
                        SPRITE_DE_INGREDIENTE_Y_CORTE,
                        SPRITE_MINI_DE_INGREDIENTE_Y_CORTE, COLOR_TRANSPARENTE)
class Ingrediente:
    """ Esta clase contiene un ingrediente. Tiene un nombre y una
    imagen. La imagen es un atributo de solo lectura que depende del nombre.
    La imagen depende del nombre y del estado:
    troceado, cocinado, etc. """
    def __init__(self, nombre: str):
        """ Crea un ingrediente entero y crudo.
        :param nombre: uno de INGREDIENTES (tomate, patata, cebolla...) """
        self.nombre = nombre
        self.corte = ENTERO
        self.coccion = CRUDO
        

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, value: str):
        if not isinstance(value, str):
            raise TypeError("El nombre del ingrediente debe ser un str")
        elif value.lower() not in INGREDIENTES:
            raise ValueError("Los nombres válidos son " + str(INGREDIENTES))
        else:
            self.__nombre = value.lower()

    @property
    def imagen(self) -> tuple:
        """ La imagen depende del nombre y del estado del ingrediente """
        if self.coccion == COCINADO:
            return SPRITE_COCINADO
        elif self.corte==TRITURADO:
            return SPRITE_TRITURADO
        else:
            #Crudo, y entero o cortado depende de la pareja (nombre, corte)
            return SPRITE_DE_INGREDIENTE_Y_CORTE[(self.nombre, self.corte)]
    @property
    def se_puede_cortar(self) -> bool:
        """ True si la tabla lo cambiaría: tiene que ser de los que se
        cortan, estar entero y estar crudo """
        return (self.nombre in INGREDIENTES_A_CORTAR and self.corte == ENTERO
                and self.coccion == CRUDO)    

    @property
    def corte(self) -> str:
        return self.__corte
    

    @corte.setter
    def corte(self, corte: str):
        if not isinstance(corte, str):
            raise TypeError('El corte debe estar en forma de cadena de texto.')
        elif corte.lower() not in ESTADO_CORTE:
            raise ValueError('Los estados de corte válidos son ' + str(ESTADO_CORTE))
        else:
            self.__corte = corte.lower()

    @property
    def coccion(self) -> str:
        return self.__coccion

    @coccion.setter
    def coccion(self, coccion: str):
        if not isinstance(coccion, str):
            raise TypeError('El estado de coccion debe estar en forma de cadena de texto.')
        elif coccion.lower() not in ESTADO_COCCION:
            raise ValueError('Los estados de cocción válidos son ' + str(ESTADO_COCCION))
        else:
            self.__coccion = coccion.lower()


    def dibujar_mini(self, x: int, y: int):
        """ Dibuja el ingrediente en pequeño 8x8 con su esquina superior
        izquierda en (x, y). Crudo y entero o cortado: usa su mini.
        Triturado o cocinado: no tienen mini, así que se pinta su sprite de
        16 x 16 a la mitad. pyxel escala desde el centro del sprite (pintado
        en (x, y) saldría en (x + 4, y + 4)), por eso se resta 4. """
        if self.coccion == CRUDO and self.corte != TRITURADO:
            sprite = SPRITE_MINI_DE_INGREDIENTE_Y_CORTE[(self.nombre, self.corte)]
            pyxel.blt(x, y, *sprite, COLOR_TRANSPARENTE)
        else:
            pyxel.blt(x - 4, y - 4, *self.imagen, COLOR_TRANSPARENTE, scale=0.5)
    def cortar(self):
        """corta el ingrediente solo si se puede: tiene que ser de los que
        se cortan, estar entero y estar crudo. Si no, no hace nada: el huevo,
        lo triturado y lo cocinado se quedan como están. """
        if self.se_puede_cortar:
            self.corte = CORTADO
