"""
Proyecto final Service Rush - Programación UC3M
Autores: (poned aquí vuestros nombres)

Clase Chef: cada uno de los dos cocineros del juego.
"""
from constantes import (DIRECCIONES, SPRITE_CHEF1, SPRITE_CHEF1_ARRIBA,
                        SPRITE_CHEF1_IZQUIERDA, SPRITE_CHEF1_DERECHA,
                        SPRITE_CHEF2, SPRITE_CHEF2_ARRIBA,
                        SPRITE_CHEF2_IZQUIERDA, SPRITE_CHEF2_DERECHA,VELOCIDAD_CHEF)
from plato import Plato


class Chef:
    """ Un cocinero del juego. Hay dos: la Chef 1 (zona de arriba, teclas
    W A S D y Mayús izquierda) y el Chef 2 (zona de abajo, flechas y Mayús
    derecha).

    Atributos:
    - x, y: posición en píxeles de la esquina superior izquierda del sprite
    - numero: 1 o 2, para saber qué sprites usar
    - direccion: hacia dónde mira ("arriba", "abajo", "izquierda", "derecha")
    - plato: None si tiene las manos vacías, o el Plato que lleva
    - bloqueo: fotogramas que le quedan sin poder moverse ni actuar
      (se usa mientras corta en la tabla)

    La imagen es un atributo de solo lectura: se calcula a partir del
    número del chef y de su dirección. """

    def __init__(self, x: int, y: int, numero: int):
        """ Crea un chef en una posición.
        param x: la x inicial del chef, en píxeles
        param y: la y inicial del chef, en píxeles
        param numero: el número del chef (1 o 2)
        """
        self.x = x
        self.y = y
        self.numero = numero
        # Al empezar mira hacia abajo (es el sprite SPRITE_CHEF1 / SPRITE_CHEF2)
        self.direccion = "abajo"
        # Al principio no lleva plato y no está bloqueado
        self.plato = None
        self.bloqueo = 0

   
    # Properties y setters
    @property
    def imagen(self) -> tuple:
        """ Sprite del chef según su número y la dirección hacia la que
        mira. Es de solo lectura: no se guarda, se calcula cada vez. """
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
    @plato.setter
    def plato(self, plato: Plato):
        if plato is not None and not isinstance(plato, Plato):
            raise TypeError("El chef solo puede llevar un Plato o nada (None)")
        else:
            self.__plato = plato

    @property
    def direccion(self) -> str:
        return self.__direccion

    @direccion.setter
    def direccion(self, direccion: str):
        if not isinstance(direccion, str):
            raise TypeError('La dirección debe ir en formato de cadena de texto.')
        elif direccion not in DIRECCIONES:
            raise ValueError('La dirección debe ser arriba, abajo, derecha o izquierda.')
        else:
            self.__direccion = direccion

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x debe ser un int")
        elif x < 0:
            raise ValueError("La x no puede ser negativa")
        else:
            self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y debe ser un int")
        elif y < 0:
            raise ValueError("La y no puede ser negativa")
        else:
            self.__y = y

    @property
    def numero(self) -> int:
        return self.__numero

    @numero.setter
    def numero(self, numero: int):
        if not isinstance(numero, int):
            raise TypeError('El formato del número debe ser entero.')
        elif numero not in (1, 2):
            raise ValueError('El número debe ser el 1 o el 2.')
        else:
            self.__numero = numero

    @property
    def bloqueo(self) -> int:
        """ Fotogramas que le quedan al chef sin poder moverse ni actuar """
        return self.__bloqueo

    @bloqueo.setter
    def bloqueo(self, bloqueo: int):
        if not isinstance(bloqueo, int):
            raise TypeError("El bloqueo debe ser un int")
        elif bloqueo < 0:
            raise ValueError("El bloqueo no puede ser negativo")
        else:
            self.__bloqueo = bloqueo

    # Métodos
    def actualizar(self):
        """ Se llama en cada fotograma desde Juego.update(): si el chef
        está bloqueado, descuenta un fotograma. A 30 FPS, 30 fotogramas
        son 1 segundo. """
        if self.bloqueo > 0:
            self.bloqueo = self.bloqueo - 1

    # El tipo de cocina va entre comillas ("Cocina") para no tener que
    # importar la clase Cocina, lo que podría provocar un import circular.
    def mover(self, direccion: str, cocina: "Cocina"):
        """ Mueve al chef un píxel en una dirección, siempre que no choque
        con nada. El chef solo puede pisar el suelo, así que no atraviesa
        las encimeras ni la barra central y nunca sale de su zona.
        param direccion: 'izquierda', 'derecha', 'arriba' o 'abajo'
        param cocina: la cocina, para saber qué casillas son suelo
        """
        # Si está cortando, no puede moverse
        if self.bloqueo > 0:
            return                 #Si está cortando el método acaba aquí, por eso solo hay return

        # Comprobamos el tipo y el valor de la dirección
        if not isinstance(direccion, str):
            raise TypeError("La dirección debe ser un string")
        elif direccion.lower() not in DIRECCIONES:
            raise ValueError("La dirección debe estar en " + str(DIRECCIONES))
        # Pasamos la dirección a minúsculas para evitar problemas con las
        # mayúsculas
        direccion = direccion.lower()

        # El chef gira hacia la dirección pulsada aunque luego no pueda
        # avanzar (por ejemplo, si está pegado a una encimera)
        self.direccion = direccion

        # Calculamos la posición nueva sin mover todavía al chef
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

        # El chef mide 16 x 16 y puede pisar hasta 4 casillas a la vez, así
        # que comprobamos que sus 4 esquinas caen en el suelo. Sumamos 15 y
        # no 16 porque, si el chef empieza en x, su último píxel es x + 15.
        if (cocina.es_suelo(nueva_x, nueva_y)
                and cocina.es_suelo(nueva_x + 15, nueva_y)
                and cocina.es_suelo(nueva_x, nueva_y + 15)
                and cocina.es_suelo(nueva_x + 15, nueva_y + 15)):
            self.x = nueva_x
            self.y = nueva_y

    def accion(self, cocina: "Cocina"):
        """ Tecla de acción: actúa sobre la estación que el chef tiene
        delante. Lo que pase depende de esa estación (polimorfismo): el
        chef solo llama a su método accion y se pasa a sí mismo, para que
        la estación pueda mirar y cambiar el plato que lleva.
        param cocina: la cocina, para saber qué estación hay delante
        """
        # Si está cortando, no puede actuar
        if self.bloqueo > 0:
            return

        # Partimos del centro del chef (y no de su esquina, porque puede
        # estar entre dos casillas) y avanzamos una casilla (16 píxeles)
        # en la dirección hacia la que mira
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
            estacion.accion(self)   #comprueba que hay enfrente del chef, si no hay nada 
                                    #puede andar, sino ve cual es la estación para ver 
                                    #como interactuar con ella