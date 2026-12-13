"""
Proyecto final Service Rush - Programación UC3M

Archivo principal del proyecto. Crea el objeto Juego, que en su __init__
inicializa pyxel y ejecuta el juego.
"""
import constantes
from juego import Juego

# Crear el objeto Juego también inicializa pyxel y arranca el juego
juego = Juego(constantes.ANCHO, constantes.ALTO)
