"""
Proyecto final Service Rush - Programación UC3M
Autores: (poned aquí vuestros nombres)

Estaciones de la cocina: todas las casillas que no son suelo.

Usamos herencia: la clase madre Estacion tiene lo que comparten todas
(tipo, sprite, dibujar, accion y actualizar) y cada clase hija sobrescribe
accion con lo que hace esa estación cuando un chef pulsa la tecla de
acción delante de ella (polimorfismo).

    Estacion
    ├── Pared
    ├── Cajon
    ├── PilaPlatos
    ├── Basura
    ├── Entrega
    ├── Superficie   (encimeras y superficies de paso)
    ├── Tabla
    └── Aparato
        ├── Batidora
        └── Sarten
"""
import constantes
import pyxel
from plato import Plato
from ingrediente import Ingrediente


class Estacion:
    """ Clase madre de todas las casillas que no son suelo. Tiene un tipo
    (el código del mapa, por ejemplo "tabla" o "cajon_tomate") y un sprite
    que depende de ese tipo. """

    def __init__(self, tipo: str):
        """ :param tipo: el código de la casilla en MAPA_COCINA """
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
        """ Sprite de la casilla. Es de solo lectura: depende del tipo """
        return constantes.SPRITES_CASILLAS[self.tipo]

    def dibujar(self, x: int, y: int):
        """ Dibuja la casilla en la posición (x, y) de la pantalla """
        pyxel.blt(x, y, *self.sprite)

    def accion(self, chef: "Chef"):
        """ Lo que pasa cuando un chef pulsa la tecla de acción delante.
        Por defecto no hace nada; cada estación lo sobrescribe.
        :param chef: el chef que ha pulsado la tecla """
        pass

    def actualizar(self):
        """ Se llama en cada fotograma. Por defecto no hace nada; solo lo
        sobrescriben las estaciones que necesitan contar tiempo (la tabla). """
        pass


class Pared(Estacion):
    """ Separa las zonas en la barra central. No guarda nada ni hace nada,
    así que no sobrescribe ningún método. """
    pass


class Cajon(Estacion):
    """ Fuente ilimitada de un ingrediente crudo. Una sola clase sirve para
    los cinco cajones: el ingrediente que da depende de su tipo. """

    @property
    def ingrediente(self) -> str:
        """ Nombre del ingrediente que da este cajón (de solo lectura) """
        return constantes.INGREDIENTE_DE_CAJON[self.tipo]

    def accion(self, chef: "Chef"):
        """ Si el chef lleva un plato, se le añade un ingrediente nuevo,
        que siempre empieza entero y crudo """
        if chef.plato is not None:
            chef.plato.anadir(Ingrediente(self.ingrediente))


class PilaPlatos(Estacion):
    """ Pila de platos vacíos. Variante propia del ciclo de platos: la pila
    es limitada y da como mucho MAX_PLATOS platos por nivel. Al empezar un
    nivel nuevo, la cocina la vuelve a llenar (Cocina.reponer_platos). """

    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.platos_restantes = constantes.MAX_PLATOS

    def accion(self, chef: "Chef"):
        """ Da un plato vacío si el chef tiene las manos vacías y quedan
        platos en la pila """
        if chef.plato is None and self.platos_restantes > 0:
            chef.plato = Plato()
            self.platos_restantes = self.platos_restantes - 1

    def dibujar(self, x: int, y: int):
        """ Dibuja la pila y, encima, cuántos platos quedan """
        super().dibujar(x, y)
        pyxel.text(x + 6, y + 5, str(self.platos_restantes), constantes.COLOR_TEXTO)


class Basura(Estacion):
    """ Cubo de basura, compartido por los dos chefs. """

    def accion(self, chef: "Chef"):
        """ Vacía el plato del chef. El plato no se destruye: se queda
        vacío en sus manos """
        if chef.plato is not None:
            chef.plato.vaciar()


class Entrega(Estacion):
    """ Mostrador de entrega (Sprint 4) """
    pass


class Superficie(Estacion):
    """ Encimera libre o superficie de paso de la barra central. Puede
    guardar un plato. Las superficies de paso son la forma de pasar platos
    de una zona a otra. """

    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = None          # None o el Plato que hay encima

    def accion(self, chef: "Chef"):
        """ Tres casos:
        - manos vacías y hay un plato: el chef lo coge
        - lleva plato y la superficie está libre: lo deja
        - lleva plato y ya hay otro: echa sus ingredientes en el otro plato
          (así se juntan ingredientes de las dos zonas). Si lleva una receta
          terminada no hace nada, para no perderla. """
        if chef.plato is None and self.contenido is not None:
            # Primero se pasa el plato al chef y después se vacía la
            # superficie; al revés, el plato se perdería
            chef.plato = self.contenido
            self.contenido = None
        elif chef.plato is not None and self.contenido is None:
            self.contenido = chef.plato
            chef.plato = None
        elif (chef.plato is not None and self.contenido is not None
              and chef.plato.preparacion is None):
            for ingrediente in chef.plato.vaciar():
                self.contenido.anadir(ingrediente)

    def dibujar(self, x: int, y: int):
        """ Dibuja la encimera o el paso y, si lo hay, el plato encima """
        super().dibujar(x, y)
        if self.contenido is not None:
            self.contenido.dibujar(x, y)


class Tabla(Estacion):
    """ Tabla de cortar. Guarda ingredientes y, pasado TIEMPO_CORTAR,
    corta los que se pueden cortar (el huevo no se corta). Mientras corta,
    el chef queda bloqueado y no puede moverse ni actuar. """

    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = []            # lista de ingredientes en la tabla
        self.tiempo_restante = 0       # fotogramas que faltan para cortar

    def accion(self, chef: "Chef"):
        """ Con un plato con ingredientes, los deja en la tabla y empieza a
        cortar. Con un plato vacío, recoge lo que haya en la tabla. Mientras
        corta, o si el chef no lleva plato, no hace nada. """
        if chef.plato is None or self.tiempo_restante > 0:
            return
        if (not chef.plato.vacio and chef.plato.preparacion is None
                and len(self.contenido) == 0):
            # Dejar los ingredientes y ver si alguno se puede cortar
            self.contenido = chef.plato.vaciar()
            hay_que_cortar = False
            for ingrediente in self.contenido:
                if ingrediente.nombre in constantes.INGREDIENTES_A_CORTAR:
                    hay_que_cortar = True
            # Si hay algo que cortar, empieza la cuenta atrás y se bloquea
            # al chef el mismo tiempo
            if hay_que_cortar:
                self.tiempo_restante = constantes.TIEMPO_CORTAR
                chef.bloqueo = constantes.TIEMPO_CORTAR
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_CORTAR)

        elif chef.plato.vacio and len(self.contenido) > 0:
            # Recoger lo cortado con el plato vacío
            for ingrediente in self.contenido:
                chef.plato.anadir(ingrediente)
            self.contenido = []

    def actualizar(self):
        """ Se llama en cada fotograma: descuenta el tiempo de corte y, al
        llegar a 0, corta los ingredientes que se pueden cortar """
        if self.tiempo_restante > 0:
            self.tiempo_restante = self.tiempo_restante - 1
            if self.tiempo_restante == 0:
                for ingrediente in self.contenido:
                    if ingrediente.nombre in constantes.INGREDIENTES_A_CORTAR:
                        ingrediente.corte = constantes.CORTADO

    def dibujar(self, x: int, y: int):
        """ Dibuja la tabla, el último ingrediente que hay encima (más
        pequeño) y, mientras corta, una barra que indica cuánto falta """
        super().dibujar(x, y)
        if len(self.contenido) > 0:
            ultimo = self.contenido[-1]
            pyxel.blt(x, y, *ultimo.imagen, constantes.COLOR_TRANSPARENTE, scale=0.6)
        if self.tiempo_restante > 0:
            # Parte hecha de la barra: regla de tres con el tiempo de corte
            hecho = 14 * (constantes.TIEMPO_CORTAR - self.tiempo_restante) // constantes.TIEMPO_CORTAR
            pyxel.rect(x + 1, y + 13, 14, 2, 0)        # fondo de la barra
            pyxel.rect(x + 1, y + 13, hecho, 2, 11)    # parte hecha, en verde


class Aparato(Estacion):
    """ Clase madre de la batidora y la sartén. Todos los ingredientes del
    plato entran juntos. Si forman una receta de este aparato se convierten
    en esa preparación; si no, el aparato los procesa igualmente (cada uno
    a su manera, con el método procesar) y ya no sirven para ninguna receta,
    así que hay que tirarlos a la basura. """

    def __init__(self, tipo: str):
        super().__init__(tipo)
        self.contenido = []          # ingredientes que no formaron receta
        self.preparacion = None      # nombre de la receta, si se formó

    def buscar_receta(self, ingredientes: list):
        """ Devuelve el nombre de la receta de este aparato que coincide
        exactamente con los ingredientes, o None si no hay ninguna.
        Cada ingrediente se convierte en una pareja (nombre, corte), igual
        que en las recetas de constantes.py. Ordenamos las dos listas para
        que no importe el orden en que se añadieron los ingredientes, y al
        comparar las listas enteras nos aseguramos de que no falte ni sobre
        nada.
        :param ingredientes: lista de objetos Ingrediente """
        del_plato = sorted([(i.nombre, i.corte) for i in ingredientes])
        for receta in constantes.RECETAS:
            if (receta["aparato"] == self.tipo
                    and sorted(receta["ingredientes"]) == del_plato):
                return receta["nombre"]
        return None

    def procesar(self, ingredientes: list):
        """ Lo que hace el aparato si los ingredientes no son una receta.
        Aquí no hace nada: lo sobrescriben Batidora y Sarten. """
        pass

    def accion(self, chef: "Chef"):
        """ Con un plato con ingredientes y el aparato vacío, los mete y
        forma la receta o los procesa. Con un plato vacío, saca lo que haya
        dentro (la preparación o los ingredientes procesados). """
        if chef.plato is None:
            return
        vacio_aparato = len(self.contenido) == 0 and self.preparacion is None

        if not chef.plato.vacio and chef.plato.preparacion is None and vacio_aparato:
            # Meter los ingredientes en el aparato
            ingredientes = chef.plato.vaciar()
            receta = self.buscar_receta(ingredientes)
            if receta is not None:
                self.preparacion = receta
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PREPARACION_LISTA)
            else:
                # Polimorfismo: se ejecuta el procesar de Batidora o de Sarten
                self.procesar(ingredientes)
                self.contenido = ingredientes

        elif chef.plato.vacio and not vacio_aparato:
            # Sacar lo que haya dentro con el plato vacío
            if self.preparacion is not None:
                chef.plato.preparacion = self.preparacion
                self.preparacion = None
            else:
                for ingrediente in self.contenido:
                    chef.plato.anadir(ingrediente)
                self.contenido = []

    def dibujar(self, x: int, y: int):
        """ Dibuja el aparato y, encima y más pequeño, lo que tiene dentro """
        super().dibujar(x, y)
        if self.preparacion is not None:
            sprites = {
                constantes.GAZPACHO: constantes.SPRITE_PLATO_GAZPACHO,
                constantes.TORTILLA: constantes.SPRITE_PLATO_TORTILLA,
                constantes.HUEVOS_ROTOS: constantes.SPRITE_PLATO_HUEVOS_ROTOS,
            }
            pyxel.blt(x, y, *sprites[self.preparacion], constantes.COLOR_TRANSPARENTE, scale=0.6)
        elif len(self.contenido) > 0:
            pyxel.blt(x, y, *self.contenido[-1].imagen, constantes.COLOR_TRANSPARENTE, scale=0.6)


class Batidora(Aparato):
    """ Batidora (zona de arriba). Hace el gazpacho. Si los ingredientes no
    son una receta, los tritura. """

    def procesar(self, ingredientes: list):
        """ Tritura todos los ingredientes y suena la batidora """
        for ingrediente in ingredientes:
            ingrediente.corte = constantes.TRITURADO
        pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_BATIDORA)


class Sarten(Aparato):
    """ Sartén (zona de abajo). Hace la tortilla y los huevos rotos. Si los
    ingredientes no son una receta, los cocina. """

    def procesar(self, ingredientes: list):
        """ Cocina todos los ingredientes y suena la sartén """
        for ingrediente in ingredientes:
            ingrediente.coccion = constantes.COCINADO
        pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_SARTEN)