"""
Proyecto final Service Rush - Programación UC3M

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
    def dibujar_ingredientes(self, ingredientes: list, x: int, y: int):
        """ Pinta los cuatro primeros ingredientes de la lista en pequeño,
        en una cuadrícula de 2 x 2 dentro de la casilla (x, y). Lo usan la
        tabla y los aparatos. Sin __ delante: si fuera privado, las clases
        hijas no lo encontrarían (Python le cambia el nombre). """
        for i in range(min(len(ingredientes), 4)):
            columna = i % 2
            fila = i // 2
            ingredientes[i].dibujar_mini(x + columna * 8, y + fila * 8)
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
        """ Si el chef lleva un plato sin preparación, se le añade un
        ingrediente entero y crudo. A un gazpacho no se le echa cebolla. """
        if chef.plato is not None and chef.plato.preparacion is None:
             chef.plato.anadir(Ingrediente(self.ingrediente))


class PilaPlatos(Estacion):
    """ Fuente ilimitada de platos vacíos.
    La versión con platos limitados (MAX_PLATOS por nivel) está comentada:
    sin el ciclo de platos, los platos entregados no vuelven y a partir del
    nivel 6 habría más pedidos que platos. """
    # def __init__(self, tipo: str):
    #     super().__init__(tipo)
    #     self.__platos_restantes = constantes.MAX_PLATOS

    # @property
    # def platos_restantes(self) -> int:
    #     return self.__platos_restantes

    def accion(self, chef: "Chef"):
        """ Da un plato vacío al chef si tiene las manos vacías. Los platos
        son ilimitados (la versión limitada está comentada). """
        # versión limitada: if chef.plato is None and self.__platos_restantes > 0:
        if chef.plato is None:
            chef.plato = Plato()
            # self.__platos_restantes = self.__platos_restantes - 1

    # def dibujar(self, x: int, y: int):
    #     super().dibujar(x, y)
    #     # Número de platos que quedan, en la esquina de abajo a la derecha
    #     # sobre un recuadro oscuro: en blanco sobre los platos no se lee
    #     texto = str(self.__platos_restantes)
    #     ancho = len(texto) * 4 + 1           # cada carácter mide 4 px
    #     pyxel.rect(x + 16 - ancho, y + 9, ancho, 7, constantes.COLOR_FONDO_COMANDAS)
    #     pyxel.text(x + 17 - ancho, y + 10, texto, constantes.COLOR_TEXTO)

class Basura(Estacion):
    """ Cubo de basura, compartido por los dos chefs. """

    def accion(self, chef: "Chef"):
        """ Vacía el plato del chef. El plato no se destruye: se queda
        vacío en sus manos """
        if chef.plato is not None:
            chef.plato.vaciar()


class Entrega(Estacion):
   
    """ Mostrador de entrega. La Chef 1 deja aquí el plato terminado:
    si coincide con un pedido se completa y, si no, es un fallo.
    """
    def __init__(self, tipo: str, tablero: "TableroComandas"):
        """ :param tipo: ENTREGA
        :param tablero: el tablero de comandas, que es quien sabe qué
        pedidos hay y lleva la puntuación y los fallos """
        super().__init__(tipo)
        self.__tablero = tablero

    @property
    def tablero(self) -> "TableroComandas":
        return self.__tablero

    def accion(self, chef: "Chef"):
        """Sin plato o con el plato vacío no pasa nada. Con un plato lleno,
        el tablero lo compara con los pedidos (un plato con ingredientes
        sueltos tiene preparación None, así que no coincide con ninguno
        y cuenta como fallo). Después el plato desaparece. """
        if chef.plato is None or chef.plato.vacio:
            return
        if self.__tablero.entregar(chef.plato.preparacion):
            pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PEDIDO_SERVIDO)
        else:
            pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PEDIDO_PERDIDO)
        chef.plato = None


class Superficie(Estacion):
    """ Encimera libre o superficie de paso de la barra central. Puede
    guardar un plato. Las superficies de paso son la forma de pasar platos
    de una zona a otra. """

    def __init__(self, tipo: str):
        """ :param tipo: ENCIMERA o PASO. Empieza sin plato encima. """
        super().__init__(tipo)
        self.__contenido = None          # None o un Plato

    @property
    def contenido(self) -> Plato:
        """ El plato que hay encima, o None """
        return self.__contenido

    def accion(self, chef: "Chef"):
        """ Con las manos vacías, coge el plato que haya. Con un plato, lo deja
        si la superficie está libre o lo vierte en el que ya hay. """
        if chef.plato is None and self.__contenido is not None:
            # si manos vacías y hay plato, cogerlo
            chef.plato = self.__contenido
            self.__contenido = None
        elif chef.plato is not None and self.__contenido is None:
            # si lleva plato y está libre, dejarlo
            self.__contenido = chef.plato
            chef.plato = None
        elif chef.plato is not None and self.__contenido is not None:
            # si lleva plato y hay otro,  verter el suyo en el de la superficie
            self.__verter(chef.plato, self.__contenido)

    def __verter(self, origen: Plato, destino: Plato):
        """ Vacía el plato origen (el del chef) en destino (el de la superficie).
        Reglas:
        -un plato vacío no vierte nada (el enunciado dice «lleno»);
        -si destino ya tiene una preparación, no pasa nada;
        -una preparación solo pasa a un plato vacío;
        -los ingredientes sueltos se añaden a los que ya haya. """
        if origen.vacio or destino.preparacion is not None:
            return
        if origen.preparacion is not None:
            if destino.vacio:
                destino.preparacion = origen.preparacion
                origen.vaciar()
        else:
            for ingrediente in origen.vaciar():
                destino.anadir(ingrediente)

    def dibujar(self, x: int, y: int):
        """ Dibuja la superficie y, si hay un plato, el plato encima. """
        super().dibujar(x, y)          # dibuja la encimera o el paso
        if self.__contenido is not None:
            self.__contenido.dibujar(x, y)


class Tabla(Estacion):
    """ Tabla de cortar. Guarda ingredientes y, pasado TIEMPO_CORTAR,
    corta los que se pueden cortar (el huevo no se corta). Mientras corta,
    el chef queda bloqueado y no puede moverse ni actuar. """

    def __init__(self, tipo: str):
        """ :param tipo: TABLA. Empieza sin ingredientes y sin cortar. """
        super().__init__(tipo)
        self.__contenido = []            # lista de ingredientes
        self.__tiempo_restante = 0       # fotogramas que faltan para cortar

    @property
    def contenido(self) -> list:
        """ Los ingredientes que hay en la tabla """
        return self.__contenido

    @property
    def tiempo_restante(self) -> int:
        """ Fotogramas que faltan para terminar de cortar (0 si no corta) """
        return self.__tiempo_restante

    def accion(self, chef: "Chef"):
        """ Con ingredientes sueltos y la tabla libre, los deja en la tabla y,
        si alguno se puede cortar, empieza a cortar (el chef queda bloqueado
        TIEMPO_CORTAR fotogramas). Con el plato vacío recoge lo que haya.
        Mientras corta no se puede hacer nada. """
        if chef.plato is None or self.__tiempo_restante > 0:
            return
        if (not chef.plato.vacio and chef.plato.preparacion is None
                and len(self.__contenido) == 0):
            # dejar los ingredientes; si hay algo que cortar, empieza a
            # cortar y el chef se queda bloqueado mientras tanto
            self.__contenido = chef.plato.vaciar()
            hay_que_cortar = False
            for ingrediente in self.__contenido:
                if ingrediente.se_puede_cortar:
                    hay_que_cortar = True
            # Si hay algo que cortar, empieza la cuenta atrás y se bloquea
            # al chef el mismo tiempo
            if hay_que_cortar:
                self.__tiempo_restante = constantes.TIEMPO_CORTAR
                chef.bloqueo = constantes.TIEMPO_CORTAR
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_CORTAR)

        elif chef.plato.vacio and len(self.__contenido) > 0:
            # recoger lo cortado con el plato vacío
            for ingrediente in self.__contenido:
                chef.plato.anadir(ingrediente)
            self.__contenido = []

    def actualizar(self):
        """ Cada fotograma descuenta el tiempo; al llegar a 0, corta.
        La regla de qué se puede cortar vive en Ingrediente.cortar() """
        if self.__tiempo_restante > 0:
            self.__tiempo_restante = self.__tiempo_restante - 1
            if self.__tiempo_restante == 0:
                for ingrediente in self.__contenido:
                    ingrediente.cortar()

    def dibujar(self, x: int, y: int):
        """ Dibuja la tabla, los ingredientes que hay encima (hasta cuatro,
        en pequeño) y, mientras corta, una barra que indica cuánto falta """
        super().dibujar(x, y)
        self.dibujar_ingredientes(self.__contenido, x, y)
        # Barra de progreso mientras corta. Va arriba porque la mitad de
        # abajo la tapa el plato de la chef, que está delante bloqueada
        if self.__tiempo_restante > 0:
            hecho = 14 * (constantes.TIEMPO_CORTAR - self.__tiempo_restante) // constantes.TIEMPO_CORTAR
            pyxel.rect(x + 1, y + 1, 14, 2, 0)
            pyxel.rect(x + 1, y + 1, hecho, 2, 11)
class Aparato(Estacion):
    """ Batidora o sartén. Convierte un conjunto de ingredientes en una
    preparación si forman una receta de este aparato. Si no, los procesa
    igualmente (cada aparato a su manera) y ya no sirven para ninguna receta. """
    def __init__(self, tipo: str, recetas: list):
        """ :param tipo: BATIDORA o SARTEN
        :param recetas: lista de objetos Receta del juego """
        super().__init__(tipo)
        self.__recetas = recetas
        self.__contenido = []          # ingredientes que no formaron receta
        self.__preparacion = None      # nombre de la receta, si se formó
    
    @property
    def contenido(self) -> list:
        """ Los ingredientes procesados que hay dentro """
        return self.__contenido
    
    @property
    def preparacion(self) -> str:
        """ La receta que hay dentro, o None """
        return self.__preparacion
    def buscar_receta(self, ingredientes: list):
        """ Devuelve el nombre de la receta de este aparato que coincide
        exactamente con los ingredientes, o None si no hay ninguna.
        La comprobación la hace la propia receta (Receta.coincide) """
        for receta in self.__recetas:
            if receta.coincide(ingredientes, self.tipo):
                return receta.nombre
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
        vacio_aparato = len(self.__contenido) == 0 and self.__preparacion is None

        if not chef.plato.vacio and chef.plato.preparacion is None and vacio_aparato:
            # si plato con ingredientes, meterlos en el aparato
            ingredientes = chef.plato.vaciar()
            receta = self.buscar_receta(ingredientes)
            if receta is not None:
                self.__preparacion = receta
                pyxel.play(constantes.CANAL_EFECTOS, constantes.SONIDO_PREPARACION_LISTA)
            else:
                # Polimorfismo: se ejecuta el procesar de Batidora o de Sarten
                self.procesar(ingredientes)
                self.__contenido = ingredientes

        elif chef.plato.vacio and not vacio_aparato:
            # si plato vacío, sacar lo que haya dentro
            if self.__preparacion is not None:
                chef.plato.preparacion = self.__preparacion
                self.__preparacion = None
            else:
                for ingrediente in self.__contenido:
                    chef.plato.anadir(ingrediente)
                self.__contenido = []

    def dibujar(self, x: int, y: int):
        """ Dibuja el aparato y, encima y más pequeño, lo que tiene dentro """
        super().dibujar(x, y)
        if self.__preparacion is not None:
            sprite = constantes.SPRITE_PLATO_DE_RECETA[self.__preparacion]
            pyxel.blt(x, y, *sprite, constantes.COLOR_TRANSPARENTE, scale = 0.6)
        else:
            self.dibujar_ingredientes(self.__contenido, x, y)
    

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
