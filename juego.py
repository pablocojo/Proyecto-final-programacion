# Importando la librería pyxel
import pyxel
# Importando la clase Chef para poder usarla en la clase Tablero
from chef import Chef
# Importando la clase Ingrediente

from cocina import Cocina
import constantes


class Juego:
    """Esta clase contiene un tablero simple"""
    def __init__(self, width: int, height: int):
        """ Método que crea el tablero.
        :param width: El ancho del tablero
        :param height: El alto del tablero
        """
        # Asignando los atributos
        self.width = width
        self.height = height
        # El tablero contendrá dos Chefs
        self.chef1 = Chef(constantes.X_CHEF1_INICIAL, constantes.Y_CHEF1_INICIAL, 1)
        self.chef2 = Chef(constantes.X_CHEF2_INICIAL,constantes.Y_CHEF2_INICIAL,2)
        
        # En este init también necesitamos inicializar pyxel
        # Esta instrucción se usa para inicializar pyxel, ver la API para más
        # parámetros
        
        self.__cocina=Cocina()
        
        pyxel.init(self.width, self.height, title="Demo de juego Pyxel",
                   display_scale=4)
        # Cargando el archivo pyxres con las imágenes
        pyxel.load("assets/practica_service_rush.pyxres")
        # Ejecutando el juego, esto llamará a los métodos update y draw en
        # cada frame, ver la API para más
        pyxel.run(self.update, self.draw)

    # Propiedades y setters
    @property
    def width(self) -> int:
        return self.__width
    
    @property
    def cocina(self)->any:
        return self.__cocina

    @property
    def height(self) -> int:
        return self.__height

    @width.setter
    def width(self, width: int):
        if not isinstance(width, int):
            raise TypeError("El ancho debe ser un entero")
        elif width < 1:
            raise ValueError("El ancho debe ser un entero positivo")
        else:
            self.__width = width

    @height.setter
    def height(self, height: int):
        if not isinstance(height, int):
            raise TypeError("El alto debe ser un entero")
        elif height < 1:
            raise ValueError("El alto debe ser un entero positivo")
        else:
            self.__height = height

    def update(self):
        """ Este es el método de pyxel que se ejecuta en cada iteración del
        juego (cada frame). Aquí hay que poner todo el código que debe
        ejecutarse en cada frame. Ahora contiene la lógica para salir del
        programa si se pulsa la tecla Q y para mover a los chefs."""
        # Para salir del juego
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
        # Para mover al chef2
        if pyxel.btn(pyxel.KEY_LEFT):
            self.chef2.mover("izquierda", self.cocina)
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.chef2.mover("derecha", self.cocina)
        if pyxel.btn(pyxel.KEY_UP):
            self.chef2.mover('arriba', self.cocina)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.chef2.mover('abajo', self.cocina)

        #Para mover al chef1
        if pyxel.btn(pyxel.KEY_A):
            self.chef1.mover("izquierda", self.cocina)
        if pyxel.btn(pyxel.KEY_D):
            self.chef1.mover("derecha", self.cocina)
        if pyxel.btn(pyxel.KEY_W):
            self.chef1.mover('arriba', self.cocina)
        if pyxel.btn(pyxel.KEY_S):
            self.chef1.mover('abajo', self.cocina)

        # Tecla de acción (solo una vez por pulsación)
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.chef1.accion(self.cocina)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.chef2.accion(self.cocina)
        

    def draw(self):
        """Este es el método de pyxel que se ejecuta en cada iteración del
        juego (cada frame). Aquí hay que poner todo el código para dibujar
        los sprites del juego.
        """
        # Borrando la pantalla anterior
        pyxel.cls(0)
        
        self.cocina.dibujar()
        # Dibujando al chef.
        # Los parámetros de pyxel.blt son (x, y, tupla_sprite)
        # El * se usa para desempaquetar la tupla del sprite
        pyxel.blt(self.chef1.x, self.chef1.y, *self.chef1.imagen, constantes.COLOR_TRANSPARENTE)
        pyxel.blt(self.chef2.x, self.chef2.y, *self.chef2.imagen, constantes.COLOR_TRANSPARENTE)

        if self.chef1.plato is not None:
            self.chef1.plato.dibujar(self.chef1.x, self.chef1.y - 8)

        if self.chef2.plato is not None:
            self.chef2.plato.dibujar(self.chef2.x, self.chef2.y - 8)
            
        
