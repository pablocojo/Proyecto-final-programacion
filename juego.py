"""
Proyecto final Service Rush - Programación UC3M

Clase Juego: crea la partida, inicializa pyxel y lleva el bucle del juego.
"""
import pyxel
from chef import Chef
from tablero_comandas import TableroComandas
from cocina import Cocina
from receta import Receta
import constantes


class Juego:
    """ La partida completa: el tablero de comandas, la cocina, los dos chefs
    y el estado del juego (jugando, fin de servicio o game over). """
    def __init__(self, width: int, height: int):
        """ Crea la partida en el nivel 1, inicializa pyxel y arranca el juego.
        :param width: ancho de la ventana en píxeles
        :param height: alto de la ventana en píxeles
        """
        self.width = width
        self.height = height
        self.__nivel = 1
        # Las recetas se crean una sola vez y las comparten tablero y cocina
        self.__recetas = []
        for datos in constantes.RECETAS:
            self.__recetas.append(Receta(datos))
        self.__tablero_comandas = TableroComandas(self.__nivel, self.__recetas)
        # La cocina y los chefs se declaran aquí vacíos; el valor de verdad lo pone
        # __preparar_cocina(), que se llama justo debajo y otra vez en cada nivel
        self.__cocina = None
        self.__chef1 = None
        self.__chef2 = None
        self.__preparar_cocina()
        self.__estado = constantes.ESTADO_JUGANDO


        # Se inicializa pyxel (ver la API para más parámetros)
        pyxel.init(self.width, self.height, title=constantes.TITULO, display_scale=constantes.ESCALA_PANTALLA)
        # Cargando el archivo pyxres con las imágenes
        pyxel.load(constantes.FICHERO_RECURSOS)
        # Los sonidos se definen después de load, porque load los reemplaza
        self.__cargar_sonidos()
        # Ejecutando el juego: llama a update y draw en cada fotograma
        pyxel.run(self.update, self.draw)

    # Propiedades y setters
    @property
    def nivel(self)->int:
        return self.__nivel
    
    @property
    def chef1(self) -> Chef:
        return self.__chef1

    @property
    def chef2(self) -> Chef:
        return self.__chef2
    @property
    def recetas(self) -> list:
        return self.__recetas
    @property
    def tablero_comandas(self) -> TableroComandas:
        return self.__tablero_comandas

    @property
    def estado(self) -> str:
        return self.__estado
    @property
    def width(self) -> int:
        return self.__width
    
    @property
    def cocina(self) -> Cocina:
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
        """ Se ejecuta en cada fotograma. Actualiza los chefs, la cocina y el
        tablero, lee las teclas (Q salir, movimiento, acción y ESPACIO para el
        siguiente nivel) y decide si se acaba el servicio o la partida. """
        self.chef1.actualizar()
        self.chef2.actualizar() # Se llama en cada fotograma: descuenta el tiempo de bloqueo 
        self.cocina.actualizar()
        # Para salir del juego
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
        
        #si el servicio esta acabado o en Game over el juego está parado
        if self.__estado == constantes.ESTADO_FIN_SERVICIO:
            if pyxel.btnp(pyxel.KEY_SPACE):
                self.__siguiente_nivel()
            return
        if self.__estado == constantes.ESTADO_GAME_OVER:
            return
        
        # Movimiento: cada chef con sus parejas (tecla, dirección)
        controles = ((self.chef1, ((pyxel.KEY_A, "izquierda"), (pyxel.KEY_D, "derecha"),
                                   (pyxel.KEY_W, "arriba"), (pyxel.KEY_S, "abajo"))),
                     (self.chef2, ((pyxel.KEY_LEFT, "izquierda"), (pyxel.KEY_RIGHT, "derecha"),
                                   (pyxel.KEY_UP, "arriba"), (pyxel.KEY_DOWN, "abajo"))))
        for chef, teclas in controles:
            for tecla, direccion in teclas:
                if pyxel.btn(tecla):
                    chef.mover(direccion, self.cocina)
       
        self.__tablero_comandas.actualizar()
        # Tecla de acción (solo una vez por pulsación)
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.chef1.accion(self.cocina)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.chef2.accion(self.cocina)
        
        
        #final de la partida o de un servicio
        if self.__tablero_comandas.fallos>= constantes.MAX_FALLOS:
            self.__estado = constantes.ESTADO_GAME_OVER
        elif self.__tablero_comandas.tiempo_restante == 0:
            self.__estado = constantes.ESTADO_FIN_SERVICIO
       

    def draw(self):
        """Este es el método de pyxel que se ejecuta en cada iteración del
        juego (cada frame). Aquí hay que poner todo el código para dibujar
        los sprites del juego.
        """
        # Borrando la pantalla anterior
        pyxel.cls(0)
        
        
        self.cocina.dibujar()
        self.tablero_comandas.dibujar()
        # Dibujando al chef.
        # Los parámetros de pyxel.blt son (x, y, tupla_sprite)
        # El * se usa para desempaquetar la tupla del sprite
        pyxel.blt(self.chef1.x, self.chef1.y, *self.chef1.imagen, constantes.COLOR_TRANSPARENTE)
        pyxel.blt(self.chef2.x, self.chef2.y, *self.chef2.imagen, constantes.COLOR_TRANSPARENTE)
        if self.chef1.plato is not None:
            self.chef1.plato.dibujar(self.chef1.x, self.chef1.y - 8)

        if self.chef2.plato is not None:
            self.chef2.plato.dibujar(self.chef2.x, self.chef2.y - 8)
        
        ###los mensajes de final, que se verán en la parte de arriba de la cocina
        if self.__estado == constantes.ESTADO_GAME_OVER:
            self.__dibujar_mensaje("GAME OVER",f"Puntos: {self.tablero_comandas.puntuacion}","Q para salir")
        
        elif self.__estado == constantes.ESTADO_FIN_SERVICIO:
            self.__dibujar_mensaje(f"Fin del nivel {self.__nivel}",f"Puntos: {self.tablero_comandas.puntuacion}", "ESPACIO: siguiente")

    
    def __siguiente_nivel(self):
        """sube nivel y se reinicia el servicio. La puntuación y los fallos los guarda el tablero, luego no cambian ni se reinician."""
        self.__nivel = self.__nivel + 1
        self.__tablero_comandas.iniciar_servicio(self.__nivel)
        self.__preparar_cocina()
        self.__estado = constantes.ESTADO_JUGANDO 
        
    def __preparar_cocina(self):
        """cocina limpia y chefs en su sitio, con las manos vacías y desde cero. Se usa al
        empezar y en cada nivel. Las recetas y el tablero no cambian: la entrega de la cocina nueva apunta al mismo tablero. """
        self.__cocina = Cocina(self.__recetas, self.__tablero_comandas)
        self.__chef1 = Chef(constantes.X_CHEF1_INICIAL, constantes.Y_CHEF1_INICIAL, 1)
        self.__chef2 = Chef(constantes.X_CHEF2_INICIAL, constantes.Y_CHEF2_INICIAL, 2)    
    
    def __dibujar_mensaje(self, linea1: str, linea2: str, linea3: str):
        """este metodo solo piinta un recuadro con tres líneas bien colocadas para mostrar de forma adecuada los mensajes de final"""
        pyxel.rect(40, 80, 112, 36, 0)
        pyxel.rectb(40, 80, 112, 36, constantes.COLOR_TEXTO)
        lineas = (linea1, linea2, linea3)
        for line in range(len(lineas)):
            # Cada carácter de pyxel mide 4 px de ancho
            x = (self.width - len(lineas[line]) * 4) // 2
            pyxel.text(x, 86 + line * 9, lineas[line], constantes.COLOR_TEXTO)   



    def __cargar_sonidos(self):
        """
        Define los efectos de sonido del juego (Sprint 5). Hay que llamarlo
        después de pyxel.load, porque load también carga los sonidos del
        fichero .pyxres y reemplazaría los nuestros.

        Pyxel tiene 64 huecos para sonidos (del 0 al 63). Cada sonido se define
        como una pequeña partitura con: pyxel.sounds[n].set(notas, tonos, volúmenes, efectos, velocidad)
        - notas: por ejemplo "c3e3g3" (do, mi, sol de la 3.ª octava); "r" es silencio
        - tonos: t triángulo, s cuadrada, p pulso, n ruido
        - volúmenes: de 0 a 7
        - efectos: n nada, s deslizar, v vibrato, f desvanecer
        - velocidad: duración de cada nota (cuanto más alto, más lento)
        Si tonos, volúmenes o efectos tienen menos letras que notas, se repite la
        última para el resto.

        Después, cada clase reproduce su sonido en el momento en que pasa la acción
        con pyxel.play(CANAL_EFECTOS, SONIDO_...).
        """
        # Cortar (Tabla): dos golpes secos de cuchillo
        pyxel.sounds[constantes.SONIDO_CORTAR].set("a3ra3", "n", "7", "f", 5)
        # Batidora (cuando tritura algo que no es una receta): zumbido grave
        pyxel.sounds[constantes.SONIDO_BATIDORA].set("c2c2c2c2c2c2", "n", "5", "v", 4)
        # Sartén (cuando cocina algo que no es una receta): chisporroteo
        pyxel.sounds[constantes.SONIDO_SARTEN].set("g3rg3rg3rg3", "n", "4", "f", 4)
        # Preparación lista (un aparato forma una receta): arpegio alegre
        pyxel.sounds[constantes.SONIDO_PREPARACION_LISTA].set("c3e3g3c4", "p", "6", "nnnf", 8)
        # Pedido servido en el mostrador de entrega: fanfarria corta
        pyxel.sounds[constantes.SONIDO_PEDIDO_SERVIDO].set("e3g3c4e4g4", "s", "6", "nnnnf", 7)
        # Pedido perdido (se acaba su tiempo): notas que bajan
        pyxel.sounds[constantes.SONIDO_PEDIDO_PERDIDO].set("g2f2e2c2", "s", "6", "nnnf", 15)        
        
