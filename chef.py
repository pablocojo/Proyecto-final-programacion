"""
Autor: Angel Garcia Olaya. PLG. UC3M
Desde: 2026-10-21
Versión: 1.2
"""
from constantes import DIRECCIONES,SPRITE_CHEF1, SPRITE_CHEF1_ARRIBA, SPRITE_CHEF1_IZQUIERDA, SPRITE_CHEF1_DERECHA, SPRITE_CHEF2, SPRITE_CHEF2_ARRIBA, SPRITE_CHEF2_IZQUIERDA, SPRITE_CHEF2_DERECHA,VELOCIDAD_CHEF 
from plato import Plato


class Chef:
    """ Una versión de la clase Chef para el proyecto final.
    Contiene propiedades, setters, un método mover.
    El sprite del chef es un atributo de solo lectura que depende de su
    posición, que es un atributo privado. """
    def __init__(self, x: int, y: int, numero: int ):
        """ Método init de la clase
        :param x: la x del chef
        :param y: la y del chef
        :param pos: la posición del chef: ("arriba", "abajo")
        """
        self.x = x
        self.y = y
        self.numero = numero
        self.direccion = 'abajo'
        # Al principio no tiene plato y no está actuando
        self.__plato = None

    @property
    def imagen(self) -> tuple:
        if self.numero == 1:
            sprites = {
                "abajo": SPRITE_CHEF1,
                "arriba": SPRITE_CHEF1_ARRIBA,
                "izquierda": SPRITE_CHEF1_IZQUIERDA,
                "derecha": SPRITE_CHEF1_DERECHA
            }
        else:
            sprites = {
                "abajo": SPRITE_CHEF2,
                "arriba": SPRITE_CHEF2_ARRIBA,
                "izquierda": SPRITE_CHEF2_IZQUIERDA,
                "derecha": SPRITE_CHEF2_DERECHA              
            }
        return sprites[self.direccion]
    @property
    def plato(self) -> Plato:
        """ El plato que lleva el chef, o None si tiene las manos vacías """
        return self.__plato

    @property
    def direccion(self) -> str:
        return self.__direccion

    @direccion.setter
    def direccion(self, direccion: str):
        if not isinstance(direccion, str):
            raise TypeError('La dirección debe ir en formato de cadena de texto.')
        elif direccion not in DIRECCIONES:
            raise ValueError('La dirección debe ser arriba, abajo, derecha o izqueirda.')
        else:
            self.__direccion = direccion 

    @property
    def x(self) -> int:
        return self.__x

    @property
    def y(self) -> int:
        return self.__y

    @property
    def numero(self) -> int:
        return self.__numero

    
    
    @plato.setter
    def plato(self, plato: Plato):
        if plato is not None and not isinstance(plato, Plato):
            raise TypeError("El chef solo puede llevar un Plato o nada (None)")
        else:
            self.__plato = plato
    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x debe ser un int")
        elif x < 0:
            raise ValueError("La x no puede ser negativa")
        else:
            self.__x = x

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y debe ser un int")
        elif y < 0:
            raise ValueError("La y no puede ser negativa")
        else:
            self.__y = y

    @numero.setter
    def numero(self, numero: int):
        if not isinstance(numero, int):
            raise TypeError('El formato del número debe ser entero.')
        elif numero not in (1,2):
            raise ValueError('El número debe ser el 1 o el 2.')
        else:
            self.__numero = numero

    

    # Notar que no podemos poner el tipo de board como Tablero ya que eso
    # requeriría importar Tablero y tendríamos un import circular, por lo que
    # indicamos el tipo usando "Tablero"
    def mover(self, direccion: str, cocina: "cocina"):
        """
        Este es un ejemplo de cómo mover al chef. No se consideran obstáculos
        en el tablero.
        :param direccion: un string que puede ser 'izquierda', 'derecha',
         'arriba' o 'abajo'
        :param board: el Tablero, podríamos haber recibido sus tamaños
         vertical y horizontal, pero como en el futuro, para mover,
         necesitaremos considerar otros componentes del tablero es mejor
         recibir el tablero completo como parámetro
        """
        DIRECCIONES = ("izquierda", "derecha", 'arriba', 'abajo')
        # Comprobando el tipo y valor de los parámetros, no podemos comprobar
        # el tipo de board ya que es un import circular
        if not isinstance(direccion, str):
            raise TypeError("La dirección debe ser un string")
        elif direccion.lower() not in DIRECCIONES:
            raise ValueError("La dirección debe estar en " + str(DIRECCIONES))
        # Convertimos la dirección a minúsculas para evitar problemas con las
        # mayúsculas
        direccion = direccion.lower()
        self.direccion = direccion
        # La posición (0, 0) del chef es la esquina superior izquierda del
        # sprite. Podemos mover al chef a la derecha si la coordenada x más a
        # la derecha del chef es menor que el tamaño del tablero. Será la
        # coordenada x del chef más el ancho del sprite. El ancho del sprite
        # es el 4º elemento de la tupla imagen.
        nueva_x = self.x
        nueva_y = self.y
        if direccion == "derecha":
            nueva_x = self.x + VELOCIDAD_CHEF
        if direccion == "izquierda":
            nueva_x = self.x - VELOCIDAD_CHEF
        if direccion == "arriba":
            nueva_y = self.y - VELOCIDAD_CHEF
        if direccion == "abajo":
            nueva_y = self.y + VELOCIDAD_CHEF

        if (cocina.es_suelo(nueva_x, nueva_y) and cocina.es_suelo(nueva_x + 15, nueva_y) and cocina.es_suelo(nueva_x, nueva_y + 15) and cocina.es_suelo(nueva_x + 15, nueva_y + 15)):
            self.x = nueva_x
            self.y = nueva_y

    def accion(self, cocina: "Cocina"):
        """ Actúa sobre la estación que el chef tiene delante """
        # Partimos del centro del chef y nos movemos una casilla en la dirección hacia la que mira

        centro_x = self.x + 8
        centro_y = self.y + 8
        if self.direccion == "arriba":
            centro_y = centro_y - 16
        elif self.direccion == "abajo":
            centro_y = centro_y + 16
        elif self.direccion == "izquierda":
            centro_x = centro_x - 16
        else:
            centro_x = centro_x + 16

        estacion = cocina.estacion_en(centro_x, centro_y)
        if estacion is not None:
            estacion.accion(self)
