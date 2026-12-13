# Importando la librería pyxel
import pyxel
# Importando la clase Chef para poder usarla en la clase Tablero
from chef import Chef
# Importando la clase Ingrediente
from tablero_comandas import TableroComandas
from sonidos import cargar_sonidos
from cocina import Cocina
from receta import Receta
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

        self.__nivel=1
        # En este init también necesitamos inicializar pyxel
        # Esta instrucción se usa para inicializar pyxel, ver la API para más
        # parámetros
        
        #Las recetas se crean una sola vez y las compartirán tablero y cocina
        self.__recetas = []
        for datos in constantes.RECETAS:
            self.__recetas.append(Receta(datos))
        self.__tablero_comandas = TableroComandas(self.__nivel, self.__recetas)
        ### La cocina y los chefs se crean aquí y otra vez en cada nivel
        self.__preparar_cocina()
        self.__estado = constantes.ESTADO_JUGANDO
        
       
        
        pyxel.init(self.width, self.height, title=constantes.TITULO, display_scale=constantes.ESCALA_PANTALLA)
        # Cargando el archivo pyxres con las imágenes
        pyxel.load(constantes.FICHERO_RECURSOS)
        # Los sonidos se definen después de load, porque load los reemplaza
        cargar_sonidos()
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

            
        
