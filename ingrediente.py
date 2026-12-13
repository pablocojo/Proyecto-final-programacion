from constantes import (INGREDIENTES, ENTERO, CRUDO, ESTADO_CORTE, ESTADO_COCCION,
                        CORTADO, TRITURADO, COCINADO,
                        TOMATE, CEBOLLA, PATATA, CHORIZO, HUEVO,
                        SPRITE_COCINADO, SPRITE_TRITURADO,
                        SPRITE_TOMATE_CORTADO, SPRITE_CEBOLLA_CORTADA,
                        SPRITE_PATATA_CORTADA, SPRITE_CHORIZO_CORTADO,
                        SPRITE_TOMATE, SPRITE_CEBOLLA, SPRITE_PATATA,
                        SPRITE_CHORIZO, SPRITE_HUEVO)
class Ingrediente:
    """ Esta clase contiene un ingrediente. Tiene un nombre y una
    imagen. La imagen es un atributo de solo lectura que depende del nombre.
    La imagen depende del nombre y del estado:
    troceado, cocinado, etc. """
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.corte = ENTERO
        self.coccion = CRUDO
        

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, value: str):
        if not isinstance(value, str):
            raise TypeError("El nombre del ingrediente debe ser un str")
        elif value.lower() not in INGREDIENTES:
            raise ValueError("Los nombres válidos son " + str(INGREDIENTES))
        else:
            self.__nombre = value.lower()

    @property
    def imagen(self) -> tuple:
        """ La imagen depende del nombre y del estado del ingrediente """
        if self.coccion == COCINADO:
            return SPRITE_COCINADO
        elif self.corte == TRITURADO:
            return SPRITE_TRITURADO
        elif self.corte == CORTADO:
            cortados = {
                TOMATE: SPRITE_TOMATE_CORTADO,
                CEBOLLA: SPRITE_CEBOLLA_CORTADA,
                PATATA: SPRITE_PATATA_CORTADA,
                CHORIZO: SPRITE_CHORIZO_CORTADO,
            }
            return cortados[self.nombre]
        else:
            enteros = {
                TOMATE: SPRITE_TOMATE,
                CEBOLLA: SPRITE_CEBOLLA,
                PATATA: SPRITE_PATATA,
                CHORIZO: SPRITE_CHORIZO,
                HUEVO: SPRITE_HUEVO,
            }
            return enteros[self.nombre]
        
    @property
    def corte(self) -> str:
        return self.__corte
    

    @corte.setter
    def corte(self, corte: str):
        if not isinstance(corte, str):
            raise TypeError('El corte debe estar en forma de cadena de texto.')
        elif corte.lower() not in ESTADO_CORTE:
            raise ValueError('Los estados de corte válidos son ' + str(ESTADO_CORTE))
        else:
            self.__corte = corte.lower()

    @property
    def coccion(self) -> str:
        return self.__coccion

    @coccion.setter
    def coccion(self, coccion: str):
        if not isinstance(coccion, str):
            raise TypeError('El estado de coccion debe estar en forma de cadena de texto.')
        elif coccion.lower() not in ESTADO_COCCION:
            raise ValueError('Los estados de cocción válidos son ' + str(ESTADO_COCCION))
        else:
            self.__coccion = coccion.lower()

    
