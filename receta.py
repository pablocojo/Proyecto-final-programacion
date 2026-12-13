from constantes import CRUDO, SPRITE_PLATO_DE_RECETA

class Receta:
    
    """Una receta del juego: qué ingredientes lleva cada uno con su corte,
    en qué aparato se prepara, cuántos puntos da, cuánto dura su pedido y
    cuánto se resta si caduca. 
    Los datos salen de los diccionarios RECETA_*de constantes.py. Una receta nunca cambia, así que no tiene setters. """

    def __init__(self, datos: dict):
        """ Crea la receta a partir de sus datos.
        """
        if not isinstance(datos, dict):
            raise TypeError("Los datos deben ser diccionario")
        self.__nombre = datos["nombre"]
        # En constantes.py es una tupla; aquí se guarda como lista
        self.__ingredientes = list(datos["ingredientes"])
        
        self.__puntos = datos["puntos"]
        self.__tiempo_limite = datos["tiempo_limite"]
        
        self.__penalizacion = datos["penalizacion"]
        self.__aparato = datos["aparato"]

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def ingredientes(self) -> list:
        """ Lista de parejas (nombre, corte) """
        return self.__ingredientes

    @property
    def aparato(self) -> str:
        return self.__aparato

    @property
    def puntos(self) -> int:
        return self.__puntos

    @property
    def tiempo_limite(self) -> int:
        """ En fotogramas """
        return self.__tiempo_limite

    @property
    def penalizacion(self) -> int:
        return self.__penalizacion

    @property
    def sprite(self) -> tuple:
        """ El sprite del plato terminado """
        return SPRITE_PLATO_DE_RECETA[self.__nombre]

    def coincide(self, ingredientes: list, aparato: str) -> bool:
        """ Dice si unos ingredientes, metidos en un aparato, forman esta receta.
        Tienen que estar justo los de la receta, ni más ni menos, cada uno con
        su corte, y todos crudos (lo cocinado ya no forma recetas).
        :param ingredientes: lista de Ingrediente (la del plato)
        :param aparato: el tipo del aparato (BATIDORA o SARTEN)
        :return: True si forman esta receta, False si no
        """
        if aparato != self.__aparato:
            return False
        # Si falta o sobra algún ingrediente, ya no puede coincidir
        if len(ingredientes) != len(self.__ingredientes):
            return False

        # Copia de la lista del plato: de aquí se van quitando los que ya
        # han contado, para que el mismo tomate no cuente dos veces
        quedan = list(ingredientes)
        for nombre, corte in self.__ingredientes:
            encontrado = None
            for ingrediente in quedan:
                if (ingrediente.nombre == nombre and ingrediente.corte == corte
                        and ingrediente.coccion == CRUDO):
                    encontrado = ingrediente
                    break
            if encontrado is None:
                return False
            # Se quita después del bucle de búsqueda, no mientras se recorre
            quedan.remove(encontrado)
        return True