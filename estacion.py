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
    """ Fuente ilimitada de platos vacíos """
    def accion(self, chef: "Chef"):
        if chef.plato is None:
            chef.plato = Plato()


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
        elif chef.plato is not None and self.contenido is not None:
            # lleva plato y hay otro → echar lo suyo en el de la superficie
            for ingrediente in chef.plato.vaciar():
                self.contenido.anadir(ingrediente)

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)          # dibuja la encimera o el paso
        if self.contenido is not None:
            self.contenido.dibujar(x, y)


class Tabla(Estacion):
    """ Tabla de cortar. Guarda ingredientes y corta los que se pueden cortar. """
    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = []            # lista de ingredientes

    def accion(self, chef: "Chef"):
        if chef.plato is None:
            return
        if not chef.plato.vacio and len(self.contenido) == 0:
            # dejar los ingredientes y cortar los que se puedan
            for ingrediente in chef.plato.vaciar():
                if ingrediente.nombre in constantes.INGREDIENTES_A_CORTAR:
                    ingrediente.corte = constantes.CORTADO
                self.contenido.append(ingrediente)
        elif chef.plato.vacio and len(self.contenido) > 0:
            # recoger lo cortado con el plato vacío
            for ingrediente in self.contenido:
                chef.plato.anadir(ingrediente)
            self.contenido = []

    def dibujar(self, x: int, y: int):
        super().dibujar(x, y)
        if len(self.contenido) > 0:
            ultimo = self.contenido[-1]
            pyxel.blt(x, y, *ultimo.imagen, constantes.COLOR_TRANSPARENTE)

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


class Sarten(Aparato):
    """ Si no es una receta, cocina los ingredientes """
    def procesar(self, ingredientes: list):
        for ingrediente in ingredientes:
            ingrediente.coccion = constantes.COCINADO