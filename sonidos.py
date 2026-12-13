import pyxel
from constantes import (SONIDO_CORTAR, SONIDO_BATIDORA, SONIDO_SARTEN,
                        SONIDO_PREPARACION_LISTA, SONIDO_PEDIDO_SERVIDO,
                        SONIDO_PEDIDO_PERDIDO)


def cargar_sonidos():
    """ Define los efectos de sonido del juego. Hay que llamarla
    después de pyxel.load, porque load reemplaza los sonidos. """
    # Cortar: dos golpes secos de cuchillo
    pyxel.sounds[SONIDO_CORTAR].set("a3ra3", "n", "7", "f", 5)
    # Batidora: zumbido grave con vibrato
    pyxel.sounds[SONIDO_BATIDORA].set("c2c2c2c2c2c2", "n", "5", "v", 4)
    # Sartén: chisporroteo
    pyxel.sounds[SONIDO_SARTEN].set("g3rg3rg3rg3", "n", "4", "f", 4)
    # Preparación lista: arpegio alegre
    pyxel.sounds[SONIDO_PREPARACION_LISTA].set("c3e3g3c4", "p", "6", "nnnf", 8)
    # Pedido servido: fanfarria corta
    pyxel.sounds[SONIDO_PEDIDO_SERVIDO].set("e3g3c4e4g4", "s", "6", "nnnnf", 7)
    # Pedido perdido: notas que bajan
    pyxel.sounds[SONIDO_PEDIDO_PERDIDO].set("g2f2e2c2", "s", "6", "nnnf", 15)