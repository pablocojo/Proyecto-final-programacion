import constantes
import pyxel
from plato import Plato
from ingrediente import Ingrediente


class Estacion:
    """ Clase madre de todas las casillas que no son suelo """
    def __init__(self, tipo: str):
        self.tipo = tipo

    @property
    def tipo(self) -> str:
        return self.__tipo

    @tipo.setter
    def tipo(self, tipo: str):
        if not isinstance(tipo, str):
            raise TypeError("El tipo debe ser un str")
        elif tipo.lower() not in constantes.SPRITES_CASILLAS:
            raise ValueError("Tipo de casilla no válido: " + tipo)
        else:
            self.__tipo = tipo.lower()

    @property
    def sprite(self) -> tuple:
        return constantes.SPRITES_CASILLAS[self.tipo]

    def dibujar(self, x: int, y: int):
        pyxel.blt(x, y, *self.sprite)

    def accion(self, chef: "Chef"):
        """ Lo que pasa cuando un chef pulsa la tecla de acción delante.
        Por defecto no hace nada; cada estación lo sobrescribe. """
        pass
    def actualizar(self):
        """ Se llama en cada fotograma. Por defecto no hace nada """
        pass


class Pared(Estacion):
    """ Separa las zonas. No guarda nada ni hace nada. """
    pass


class Cajon(Estacion):
    """ Fuente ilimitada de un ingrediente crudo """
    @property
    def ingrediente(self) -> str:
        return constantes.INGREDIENTE_DE_CAJON[self.tipo]

    def accion(self, chef: "Chef"):
        """ Si el chef lleva un plato, se le añade un ingrediente entero y crudo """
        if chef.plato is not None:
            chef.plato.anadir(Ingrediente(self.ingrediente))


class PilaPlatos(Estacion):
    """ Pila de platos limitada: da como mucho MAX_PLATOS platos vacíos """
    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.platos_restantes = constantes.MAX_PLATOS

    def accion(self, chef: "Chef"):
        # solo da plato si el chef tiene las manos vacías y quedan platos
        if chef.plato is None and self.platos_restantes > 0:
            chef.plato = Plato()
            self.platos_restantes = self.platos_restantes - 1

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)
        # número de platos que quedan, encima de la pila
        pyxel.text(x + 6, y + 5, str(self.platos_restantes), constantes.COLOR_TEXTO)


class Basura(Estacion):
    """ Vacía el plato del chef; el plato se queda en sus manos """
    def accion(self, chef: "Chef"):
        if chef.plato is not None:
            chef.plato.vaciar()


class Entrega(Estacion):
    """ Mostrador de entrega (Sprint 4) """
    pass


class Superficie(Estacion):
    """ Encimera libre o superficie de paso. Puede guardar un plato. """
    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = None          # None o un Plato

    def accion(self, chef: "Chef"):
        if chef.plato is None and self.contenido is not None:
            # manos vacías y hay plato → cogerlo
            chef.plato = self.contenido
            self.contenido = None
        elif chef.plato is not None and self.contenido is None:
            # lleva plato y está libre → dejarlo
            self.contenido = chef.plato
            chef.plato = None
        elif (chef.plato is not None and self.contenido is not None
              and chef.plato.preparacion is None):
            # lleva plato y hay otro → echar lo suyo en el de la superficie
            for ingrediente in chef.plato.vaciar():
                self.contenido.anadir(ingrediente)

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)          # dibuja la encimera o el paso
        if self.contenido is not None:
            self.contenido.dibujar(x, y)


class Tabla(Estacion):
    """ Tabla de cortar. Guarda ingredientes y, pasado TIEMPO_CORTAR,
    corta los que se pueden cortar. El chef queda bloqueado mientras. """
    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = []            # lista de ingredientes
        self.tiempo_restante = 0       # fotogramas que faltan para cortar

    def accion(self, chef: "Chef"):
        if chef.plato is None or self.tiempo_restante > 0:
            return
        if (not chef.plato.vacio and chef.plato.preparacion is None
                and len(self.contenido) == 0):
            # dejar los ingredientes; si hay algo que cortar, empieza a cortar
            self.contenido = chef.plato.vaciar()
            hay_que_cortar = False
            for ingrediente in self.contenido:
                if ingrediente.nombre in constantes.INGREDIENTES_A_CORTAR:
                    hay_que_cortar = True
            if hay_que_cortar:
                self.tiempo_restante = constantes.TIEMPO_CORTAR
                chef.bloqueo = constantes.TIEMPO_CORTAR
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_CORTAR)

        elif chef.plato.vacio and len(self.contenido) > 0:
            # recoger lo cortado con el plato vacío
            for ingrediente in self.contenido:
                chef.plato.anadir(ingrediente)
            self.contenido = []

    def actualizar(self):
        """ Cada fotograma descuenta el tiempo; al llegar a 0, corta """
        if self.tiempo_restante > 0:
            self.tiempo_restante = self.tiempo_restante - 1
            if self.tiempo_restante == 0:
                for ingrediente in self.contenido:
                    if ingrediente.nombre in constantes.INGREDIENTES_A_CORTAR:
                        ingrediente.corte = constantes.CORTADO

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)
        if len(self.contenido) > 0:
            ultimo = self.contenido[-1]
            pyxel.blt(x, y, *ultimo.imagen, constantes.COLOR_TRANSPARENTE, scale=0.6)
        # Barra de progreso mientras corta
        if self.tiempo_restante > 0:
            hecho = 14 * (constantes.TIEMPO_CORTAR - self.tiempo_restante) // constantes.TIEMPO_CORTAR
            pyxel.rect(x + 1, y + 13, 14, 2, 0)
            pyxel.rect(x + 1, y + 13, hecho, 2, 11)

class Aparato(Estacion):
    """ Batidora o sartén. Convierte un conjunto de ingredientes en una
    preparación si forman una receta de este aparato. Si no, los procesa
    igualmente (cada aparato a su manera) y ya no sirven para ninguna receta. """
    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = []          # ingredientes que no formaron receta
        self.preparacion = None      # nombre de la receta, si se formó

    def buscar_receta(self, ingredientes: list):
        """ Devuelve el nombre de la receta de este aparato que coincide
        exactamente con los ingredientes, o None si no hay ninguna """
        # Lista de parejas (nombre, corte), ordenada para que no importe el orden
        del_plato = sorted([(i.nombre, i.corte) for i in ingredientes])
        for receta in constantes.RECETAS:
            if (receta["aparato"] == self.tipo
                    and sorted(receta["ingredientes"]) == del_plato):
                return receta["nombre"]
        return None

    def procesar(self, ingredientes: list):
        """ Lo que hace el aparato si no es una receta. Lo sobrescriben las hijas """
        pass

    def accion(self, chef: "Chef"):
        if chef.plato is None:
            return
        vacio_aparato = len(self.contenido) == 0 and self.preparacion is None

        if not chef.plato.vacio and chef.plato.preparacion is None and vacio_aparato:
            # plato con ingredientes → meterlos en el aparato
            ingredientes = chef.plato.vaciar()
            receta = self.buscar_receta(ingredientes)
            if receta is not None:
                self.preparacion = receta
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PREPARACION_LISTA)
            else:
                self.procesar(ingredientes)
                self.contenido = ingredientes

        elif chef.plato.vacio and not vacio_aparato:
            # plato vacío → sacar lo que haya dentro
            if self.preparacion is not None:
                chef.plato.preparacion = self.preparacion
                self.preparacion = None
            else:
                for ingrediente in self.contenido:
                    chef.plato.anadir(ingrediente)
                self.contenido = []

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)
        if self.preparacion is not None:
            sprites = {
                constantes.GAZPACHO: constantes.SPRITE_PLATO_GAZPACHO,
                constantes.TORTILLA: constantes.SPRITE_PLATO_TORTILLA,
                constantes.HUEVOS_ROTOS: constantes.SPRITE_PLATO_HUEVOS_ROTOS,
            }
            pyxel.blt(x, y, *sprites[self.preparacion], constantes.COLOR_TRANSPARENTE, scale = 0.6)
        elif len(self.contenido) > 0:
            pyxel.blt(x, y, *self.contenido[-1].imagen, constantes.COLOR_TRANSPARENTE, scale = 0.6)


class Batidora(Aparato):
    """ Si no es una receta, tritura los ingredientes """
    def procesar(self, ingredientes: list):
        for ingrediente in ingredientes:
            ingrediente.corte = constantes.TRITURADO
        pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_BATIDORA)


class Sarten(Aparato):
    """ Si no es una receta, cocina los ingredientes """
    def procesar(self, ingredientes: list):
        for ingrediente in ingredientes:
            ingrediente.coccion = constantes.COCINADO
        pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_SARTEN)