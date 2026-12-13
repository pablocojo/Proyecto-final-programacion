"""
Proyecto final Service Rush - Programación UC3M
Autores: (poned aquí vuestros nombres)

Efectos de sonido del juego (Sprint 5).

Pyxel tiene 64 huecos para sonidos (del 0 al 63). Cada sonido se define
como una pequeña partitura con:
    pyxel.sounds[n].set(notas, tonos, volúmenes, efectos, velocidad)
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
import pyxel
from constantes import (SONIDO_CORTAR, SONIDO_BATIDORA, SONIDO_SARTEN,
                        SONIDO_PREPARACION_LISTA, SONIDO_PEDIDO_SERVIDO,
                        SONIDO_PEDIDO_PERDIDO)


def cargar_sonidos():
    """ Define los efectos de sonido del juego. Hay que llamarla después
    de pyxel.load, porque load también carga los sonidos del fichero
    .pyxres y reemplazaría los nuestros. """
    # Cortar (Tabla): dos golpes secos de cuchillo
    pyxel.sounds[SONIDO_CORTAR].set("a3ra3", "n", "7", "f", 5)
    # Batidora (cuando tritura algo que no es una receta): zumbido grave
    pyxel.sounds[SONIDO_BATIDORA].set("c2c2c2c2c2c2", "n", "5", "v", 4)
    # Sartén (cuando cocina algo que no es una receta): chisporroteo
    pyxel.sounds[SONIDO_SARTEN].set("g3rg3rg3rg3", "n", "4", "f", 4)
    # Preparación lista (un aparato forma una receta): arpegio alegre
    pyxel.sounds[SONIDO_PREPARACION_LISTA].set("c3e3g3c4", "p", "6", "nnnf", 8)
    # Pedido servido en el mostrador de entrega: fanfarria corta
    pyxel.sounds[SONIDO_PEDIDO_SERVIDO].set("e3g3c4e4g4", "s", "6", "nnnnf", 7)
    # Pedido perdido (se acaba su tiempo): notas que bajan
    pyxel.sounds[SONIDO_PEDIDO_PERDIDO].set("g2f2e2c2", "s", "6", "nnnf", 15)