import pyxel
import random
import constantes
from pedido import Pedido
from receta import Receta
class TableroComandas:
    """espacio de 192 x 32 px de arriba: las comandas y el marcador."""
    def __init__(self, nivel: int, recetas: list):
        """Crea el tablero en el nivel indicado.
        :param nivel: nivel del servicio (empieza en 1)
        :param recetas: lista de objetos Receta entre los que se eligen los pedidos
        """
        self.__recetas = recetas
        self.__lista_pedidos =[]
        # La puntuación y los fallos solo se ponen a 0 aquí, porque se mantienen entre niveles
        self.__puntuacion = 0
        self.__fallos = 0
        # Lo demás se reinicia en cada nivel: aquí se declara con 0 y el valor
        # de verdad lo pone iniciar_servicio(), que se llama justo debajo
        self.__nivel = 0
        self.__contador = 0
        self.__tiempo_restante = 0
        self.__pedidos_pendientes = 0
        self.__tiempo_por_pedido = 0
        self.iniciar_servicio(nivel)

    ##Estas son las propiedades
    @property
    def tiempo_por_pedido(self) -> int:
        return self.__tiempo_por_pedido
    @property
    def recetas(self) -> list:
        return self.__recetas
    @property
    def contador(self) -> int:
        return self.__contador    
    @property
    def tiempo_restante(self) -> int:
        return self.__tiempo_restante
    
    @property
    def puntuacion(self) -> int:
        return self.__puntuacion

    @property
    def fallos(self) -> int:
        return self.__fallos
    @property
    def lista_pedidos(self) -> list:
        return self.__lista_pedidos
    @property
    def pedidos_pendientes(self) -> int:
        return self.__pedidos_pendientes
    @property
    def nivel(self) -> int:
        return self.__nivel
    #Funciones de lógica
    def actualizar(self):
        
        """Se ejecuta una vez por fotograma por Juego.update()  """
        ###Reloj del servicio
        if self.__tiempo_restante >0:
            self.__tiempo_restante = self.__tiempo_restante- 1

        ###Generar pedidos
        if self.__contador >0:
            self.__contador = self.__contador - 1
        if (self.__contador ==0 and self.__pedidos_pendientes> 0 and len(self.__lista_pedidos)<constantes.MAX_PEDIDOS_ESPERA):
            receta = random.choice(self.__recetas)
            self.anadir_pedido(receta)
            self.__pedidos_pendientes = self.__pedidos_pendientes - 1
            self.__contador = self.__tiempo_por_pedido
        # Si la lista está llena, el contador se queda en 0 y se vuelve a
        # intentar en el siguiente fotograma, de modo que se sigue una regla lógica para los pedidos sin perder ninguno

        ###Cuenta atrás de cada pedido.
        # Se recorre una COPIA (list(...)) porque dentro se quitan elementos de la lista original.
        for pedido in list(self.__lista_pedidos):
            pedido.actualizar()
            if pedido.caducado:
                self.__lista_pedidos.remove(pedido)
                self.__restar_puntos(pedido.receta.penalizacion)
                self.__fallos = self.__fallos + 1
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PEDIDO_PERDIDO)

            
    def iniciar_servicio(self, nivel: int): 
        """crea un servicio nuevo. No cambia la puntuación ni los fallos.
        """
        self.__nivel = nivel
        
        self.__contador = constantes.RETRASO_PRIMER_PEDIDO
        self.__tiempo_restante = constantes.DURACION_SERVICIO
        self.__lista_pedidos = []
        self.__pedidos_pendientes = (constantes.PEDIDOS_PRIMER_NIVEL+ (nivel - 1) * constantes.PEDIDOS_EXTRA_POR_NIVEL)
        # Los tiempos están en fotogramas
        # // para ser entero y el contador llegue justo a valer cero
        self.__tiempo_por_pedido = ((constantes.DURACION_SERVICIO - constantes.RETRASO_PRIMER_PEDIDO)// self.__pedidos_pendientes)
    
    def anadir_pedido(self, receta: Receta):
        """Añade pedido con la receta indicada al final de la lista de pedidos actuales.
        Lo usa actualizar() principalmente.
        """
        
        self.__lista_pedidos.append(Pedido(receta))         
    
    
    def entregar(self, nombre_receta: str) -> bool:
        """entrega un plato lleno con la receta que tiene uno de los pedidos actuales.
        Completa el pedido que mas tiempo lleva en la lista que coincida(el primero de la lista). nombre_receta: nombre de la receta que hay en el plato
        return True si se completó un pedido, False si fue un fallo
        """
        for pedido in self.__lista_pedidos:
            if pedido.receta.nombre == nombre_receta:
                self.__puntuacion = self.__puntuacion + pedido.receta.puntos
                self.__lista_pedidos.remove(pedido)
                return True     # salimos ya del bucle para no seguir recorriendo la lista, dado que si lo hicieramos podria coincidir con otro mas
        self.__fallos = self.__fallos + 1
        return False
 
 
    def dibujar(self):
        
        """es ejecutado una vez por cada fotograma en Juego.draw()"""

        # Fondo de todo el tablero, se pinta primero para que lo demás aparezca encima
        pyxel.rect(0, 0, constantes.ANCHO, constantes.ALTO_TABLERO_COMANDAS,constantes.COLOR_FONDO_COMANDAS)



        # el marcador
        pyxel.rectb(constantes.X_MARCADOR, 0,constantes.ANCHO - constantes.X_MARCADOR,
                    constantes.ALTO_TABLERO_COMANDAS,constantes.COLOR_BORDE_COMANDAS)
        x = constantes.X_MARCADOR + 3

        # Puntuación en la fila de arriba
        pyxel.blt(x, 2, *constantes.SPRITE_ICONO_PUNTOS, constantes.COLOR_TRANSPARENTE)
        pyxel.text(x + 10, 3, str(self.__puntuacion), constantes.COLOR_TEXTO)
        
        # Nivel a la derecha de la puntuación, pegado al borde derecho.
        # Cada carácter de pyxel mide 4 px de ancho
        texto_nivel = f"Nv {self.__nivel}"
        pyxel.text(constantes.ANCHO - 1 - len(texto_nivel) * 4, 3, texto_nivel, constantes.COLOR_TEXTO)
        # Reloj (fila de abajo): minutos y segundos como variables locales
        segundos_totales = self.__tiempo_restante // constantes.FPS
        minutos = segundos_totales // 60
        segundos = segundos_totales % 60
        if segundos < 10:
            texto = f"{minutos}:0{segundos}"
        else:
            texto = f"{minutos}:{segundos}"
        pyxel.blt(x, 22, *constantes.SPRITE_ICONO_RELOJ, constantes.COLOR_TRANSPARENTE)
        pyxel.text(x + 10, 23, texto, constantes.COLOR_TEXTO)

        # Fallos (fila del medio): un icono por fallo
        for element in range(self.__fallos):
            pyxel.blt(x + element * 10, 12, *constantes.SPRITE_ICONO_FALLO,constantes.COLOR_TRANSPARENTE)

        #dibujar cada pedido, de izquierda a derecha
        for elemento in range(len(self.__lista_pedidos)):
            
            self.__lista_pedidos[elemento].dibujar(elemento * constantes.ANCHO_COMANDA)
        
    def __restar_puntos(self, puntos: int):
        """Resta puntos, y es un metodo que solo usa esta clase en privado."""
        self.__puntuacion = self.__puntuacion - puntos
        if self.__puntuacion < constantes.PUNTUACION_MINIMA:
            self.__puntuacion = constantes.PUNTUACION_MINIMA
    
            
