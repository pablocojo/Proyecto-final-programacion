

# PANTALLA Y PYXEL

ANCHO = 192
ALTO = 176
ESCALA_PANTALLA = 4             # display_scale de pyxel.init
TITULO = "Service Rush"         # título de la ventana
FPS = 30                        # fotogramas por segundo
FICHERO_RECURSOS = "assets/practica_service_rush.pyxres"
COLOR_TRANSPARENTE = 0          # colkey de los sprites con fondo transparente
COLOR_FONDO = None              # color de pyxel.cls



# CUADRÍCULA DE LA COCINA
# La pantalla tiene 11 filas de casillas: las 2 primeras (32 px) son el
# tablero de comandas y las 9 siguientes son la cocina. Las filas de la
# cocina se cuentan desde 0, como en la Figura 1, así que la y en
# píxeles de una fila es: ALTO_TABLERO_COMANDAS + fila * TAMANO_CASILLA

TAMANO_CASILLA = 16
ALTO_TABLERO_COMANDAS = 32
NUM_FILAS = 9                   # filas de la cocina (Figura 1)
NUM_COLUMNAS = 12               # columnas de la cocina (Figura 1)
FILA_BARRA = 4                  # fila de la barra central
FILAS_ZONA_ARRIBA = (1, 2, 3)   # filas de suelo de la Chef 1
FILAS_ZONA_ABAJO = (5, 6, 7)    # filas de suelo del Chef 2



# CÓDIGOS DE CASILLA (lo que se escribe en el MAPA)

SUELO = "suelo"
ENCIMERA = "encimera"
PARED = "pared"
PASO = "paso"
BASURA = "basura"
FREGADERO = "fregadero"         # solo con el ciclo de platos (Sprint 5)
RETORNO = "retorno"             # solo con el ciclo de platos (Sprint 5)
ENTREGA = "entrega"
PILA_PLATOS = "pila_platos"
TABLA = "tabla"
BATIDORA = "batidora"
SARTEN = "sarten"
CAJON_CEBOLLA = "cajon_cebolla"
CAJON_HUEVO = "cajon_huevo"
CAJON_CHORIZO = "cajon_chorizo"
CAJON_TOMATE = "cajon_tomate"
CAJON_PATATA = "cajon_patata"



# MAPA DE LA COCINA (Figura 1): NUM_FILAS filas de NUM_COLUMNAS códigos
# Se accede con MAPA_COCINA[fila][columna].
# Sin el ciclo de platos opcional, la casilla del fregadero (fila 4,
# columna 9) es PARED y la del retorno (fila 8, columna 8) es ENCIMERA.

MAPA_COCINA = (
    # Fila 0: encimera de la zona de arriba (Chef 1)
    (CAJON_CEBOLLA, CAJON_HUEVO, CAJON_CHORIZO, ENCIMERA, TABLA, ENCIMERA,
     BATIDORA, ENCIMERA, ENCIMERA, ENCIMERA, ENCIMERA, ENTREGA),
    # Filas 1 a 3: suelo de la zona de arriba
    (SUELO,) * NUM_COLUMNAS,
    (SUELO,) * NUM_COLUMNAS,
    (SUELO,) * NUM_COLUMNAS,
    # Fila 4: barra central
    (PARED, PASO, PARED, PASO, PARED, BASURA,
     PARED, PASO, PARED, PARED, PASO, PARED),
    # Filas 5 a 7: suelo de la zona de abajo
    (SUELO,) * NUM_COLUMNAS,
    (SUELO,) * NUM_COLUMNAS,
    (SUELO,) * NUM_COLUMNAS,
    # Fila 8: encimera de la zona de abajo (Chef 2)
    (CAJON_TOMATE, CAJON_PATATA, ENCIMERA, ENCIMERA, ENCIMERA, TABLA,
     ENCIMERA, SARTEN, ENCIMERA, PILA_PLATOS, ENCIMERA, ENCIMERA),
)



# CHEFS

X_CHEF1_INICIAL = 88
Y_CHEF1_INICIAL = 64
X_CHEF2_INICIAL = 88
Y_CHEF2_INICIAL = 128
DIRECCIONES = ("izquierda", "derecha", "arriba", "abajo")
VELOCIDAD_CHEF = 2 

# INGREDIENTES

TOMATE = "tomate"
CEBOLLA = "cebolla"
PATATA = "patata"
CHORIZO = "chorizo"
HUEVO = "huevo"
INGREDIENTES = (TOMATE, CEBOLLA, PATATA, CHORIZO, HUEVO)
INGREDIENTES_A_CORTAR = (TOMATE, CEBOLLA, PATATA, CHORIZO)


# Estados de corte
ENTERO = "entero"
CORTADO = "cortado"
TRITURADO = "triturado"
ESTADO_CORTE = (ENTERO, CORTADO, TRITURADO)

# Estados de cocción
CRUDO = "crudo"
COCINADO = "cocinado"
ESTADO_COCCION = (CRUDO, COCINADO)

# Qué ingrediente da cada cajón (código de cajón -> ingrediente)
INGREDIENTE_DE_CAJON = {
    CAJON_CEBOLLA: CEBOLLA,
    CAJON_HUEVO: HUEVO,
    CAJON_CHORIZO: CHORIZO,
    CAJON_TOMATE: TOMATE,
    CAJON_PATATA: PATATA,
}



# RECETAS
# Cada ingrediente de una receta es (nombre, estado de corte).
# El tiempo límite va en fotogramas y la penalización son los puntos
# que se restan si el pedido se pierde.

GAZPACHO = "gazpacho"
TORTILLA = "tortilla"
HUEVOS_ROTOS = "huevos_rotos"

RECETA_GAZPACHO = {
    "nombre": GAZPACHO,
    "ingredientes": ((TOMATE, CORTADO), (CEBOLLA, CORTADO)),
    "aparato": BATIDORA,
    "puntos": 10,
    "tiempo_limite": 48 * FPS,
    "penalizacion": 5,
}
RECETA_TORTILLA = {
    "nombre": TORTILLA,
    "ingredientes": ((PATATA, CORTADO), (CEBOLLA, CORTADO), (HUEVO, ENTERO)),
    "aparato": SARTEN,
    "puntos": 12,
    "tiempo_limite": 60 * FPS,
    "penalizacion": 6,
}
RECETA_HUEVOS_ROTOS = {
    "nombre": HUEVOS_ROTOS,
    "ingredientes": ((PATATA, CORTADO), (HUEVO, ENTERO), (CHORIZO, CORTADO)),
    "aparato": SARTEN,
    "puntos": 12,
    "tiempo_limite": 60 * FPS,
    "penalizacion": 6,
}
RECETAS = (RECETA_GAZPACHO, RECETA_TORTILLA, RECETA_HUEVOS_ROTOS)
NOMBRES_RECETAS = (GAZPACHO, TORTILLA, HUEVOS_ROTOS)


# SERVICIO, PEDIDOS Y PUNTUACIÓN (tiempos en fotogramas)

DURACION_SERVICIO = 3 * 60 * FPS        # 3 minutos
RETRASO_PRIMER_PEDIDO = 3 * FPS         # 3 segundos
MAX_PEDIDOS_ESPERA = 3
MAX_FALLOS = 3
PEDIDOS_PRIMER_NIVEL = 4
PEDIDOS_EXTRA_POR_NIVEL = 1
PUNTUACION_MINIMA = 0



# TABLERO DE COMANDAS (posiciones dentro de la franja de arriba)

ANCHO_COMANDA = 48              # ancho de cada hueco de comanda (3 x 48 = 144)
X_MARCADOR = MAX_PEDIDOS_ESPERA * ANCHO_COMANDA   # 144: empieza el marcador
COLOR_FONDO_COMANDAS = 1        # azul oscuro
COLOR_BORDE_COMANDAS = 5        # gris azulado
COLOR_TEXTO = 7                 # blanco
COLOR_TEXTO_URGENTE = 8         # rojo (pedido a punto de caducar)
SEGUNDOS_URGENTE = 10           # a partir de aquí el tiempo de la comanda sale en rojo

# Estados de la partida (Sprint 4)
ESTADO_JUGANDO = "jugando"
ESTADO_FIN_SERVICIO = "fin_servicio"
ESTADO_GAME_OVER = "game_over"



# SPRITES: (banco, u, v, ancho, alto) en FICHERO_RECURSOS


# Casillas de la cocina
SPRITE_SUELO = (0, 0, 0, 16, 16)
SPRITE_ENCIMERA = (0, 16, 0, 16, 16)
SPRITE_PARED = (0, 32, 0, 16, 16)
SPRITE_PASO = (0, 48, 0, 16, 16)
SPRITE_BASURA = (0, 64, 0, 16, 16)
SPRITE_FREGADERO = (0, 80, 0, 16, 16)
SPRITE_RETORNO = (0, 96, 0, 16, 16)
SPRITE_ENTREGA = (0, 112, 0, 16, 16)
SPRITE_PILA_PLATOS = (0, 128, 0, 16, 16)
SPRITE_TABLA = (0, 144, 0, 16, 16)
SPRITE_BATIDORA = (0, 160, 0, 16, 16)
SPRITE_SARTEN = (0, 176, 0, 16, 16)
SPRITE_CAJON_CEBOLLA = (0, 0, 16, 16, 16)
SPRITE_CAJON_HUEVO = (0, 16, 16, 16, 16)
SPRITE_CAJON_CHORIZO = (0, 32, 16, 16, 16)
SPRITE_CAJON_TOMATE = (0, 48, 16, 16, 16)
SPRITE_CAJON_PATATA = (0, 64, 16, 16, 16)

# Código de casilla -> sprite
SPRITES_CASILLAS = {
    SUELO: SPRITE_SUELO,
    ENCIMERA: SPRITE_ENCIMERA,
    PARED: SPRITE_PARED,
    PASO: SPRITE_PASO,
    BASURA: SPRITE_BASURA,
    FREGADERO: SPRITE_FREGADERO,
    RETORNO: SPRITE_RETORNO,
    ENTREGA: SPRITE_ENTREGA,
    PILA_PLATOS: SPRITE_PILA_PLATOS,
    TABLA: SPRITE_TABLA,
    BATIDORA: SPRITE_BATIDORA,
    SARTEN: SPRITE_SARTEN,
    CAJON_CEBOLLA: SPRITE_CAJON_CEBOLLA,
    CAJON_HUEVO: SPRITE_CAJON_HUEVO,
    CAJON_CHORIZO: SPRITE_CAJON_CHORIZO,
    CAJON_TOMATE: SPRITE_CAJON_TOMATE,
    CAJON_PATATA: SPRITE_CAJON_PATATA,
}

# Chefs (SPRITE_CHEF1 y SPRITE_CHEF2 son los que miran hacia abajo)
SPRITE_CHEF1 = (0, 0, 32, 16, 16)
SPRITE_CHEF1_ARRIBA = (0, 16, 32, 16, 16)
SPRITE_CHEF1_IZQUIERDA = (0, 32, 32, 16, 16)
SPRITE_CHEF1_DERECHA = (0, 48, 32, 16, 16)
SPRITE_CHEF2 = (0, 0, 48, 16, 16)
SPRITE_CHEF2_ARRIBA = (0, 16, 48, 16, 16)
SPRITE_CHEF2_IZQUIERDA = (0, 32, 48, 16, 16)
SPRITE_CHEF2_DERECHA = (0, 48, 48, 16, 16)

# Ingredientes enteros
SPRITE_TOMATE = (0, 0, 64, 16, 16)
SPRITE_CEBOLLA = (0, 16, 64, 16, 16)
SPRITE_PATATA = (0, 32, 64, 16, 16)
SPRITE_CHORIZO = (0, 48, 64, 16, 16)
SPRITE_HUEVO = (0, 64, 64, 16, 16)

# Ingredientes cortados / procesados
SPRITE_TOMATE_CORTADO = (0, 0, 80, 16, 16)
SPRITE_CEBOLLA_CORTADA = (0, 16, 80, 16, 16)
SPRITE_PATATA_CORTADA = (0, 32, 80, 16, 16)
SPRITE_CHORIZO_CORTADO = (0, 48, 80, 16, 16)
SPRITE_TRITURADO = (0, 64, 80, 16, 16)
SPRITE_COCINADO = (0, 80, 80, 16, 16)

# Platos
SPRITE_PLATO_VACIO = (0, 0, 96, 16, 16)
SPRITE_PLATO_GAZPACHO = (0, 16, 96, 16, 16)
SPRITE_PLATO_TORTILLA = (0, 32, 96, 16, 16)
SPRITE_PLATO_HUEVOS_ROTOS = (0, 48, 96, 16, 16)

# Iconos pequeños (8 x 8) para las comandas y el marcador
SPRITE_MINI_TOMATE = (0, 0, 112, 8, 8)
SPRITE_MINI_CEBOLLA = (0, 8, 112, 8, 8)
SPRITE_MINI_PATATA = (0, 16, 112, 8, 8)
SPRITE_MINI_CHORIZO = (0, 24, 112, 8, 8)
SPRITE_MINI_HUEVO = (0, 32, 112, 8, 8)
SPRITE_ICONO_FALLO = (0, 40, 112, 8, 8)
SPRITE_ICONO_RELOJ = (0, 48, 112, 8, 8)
SPRITE_ICONO_PUNTOS = (0, 64, 112, 8, 8)

# Iconos pequeños (8 x 8) de los pasos de cada receta, para las comandas
SPRITE_MINI_TOMATE_CORTADO = (0, 72, 112, 8, 8)
SPRITE_MINI_CEBOLLA_CORTADA = (0, 80, 112, 8, 8)
SPRITE_MINI_PATATA_CORTADA = (0, 88, 112, 8, 8)
SPRITE_MINI_CHORIZO_CORTADO = (0, 96, 112, 8, 8)
SPRITE_MINI_BATIDORA = (0, 104, 112, 8, 8)
SPRITE_MINI_SARTEN = (0, 112, 112, 8, 8)
SPRITE_MINI_FLECHA = (0, 120, 112, 8, 8)



# Receta -> sprite del plato terminado
SPRITE_PLATO_DE_RECETA = {
    GAZPACHO: SPRITE_PLATO_GAZPACHO,
    TORTILLA: SPRITE_PLATO_TORTILLA,
    HUEVOS_ROTOS: SPRITE_PLATO_HUEVOS_ROTOS,
}

# Ingrediente -> mini icono de 8 x 8 para las comandas
SPRITE_MINI_DE_INGREDIENTE = {
    TOMATE: SPRITE_MINI_TOMATE,
    CEBOLLA: SPRITE_MINI_CEBOLLA,
    PATATA: SPRITE_MINI_PATATA,
    CHORIZO: SPRITE_MINI_CHORIZO,
    HUEVO: SPRITE_MINI_HUEVO,
}

# (ingrediente, corte) -> mini icono de 8 x 8 para las comandas.
# Las claves son las mismas parejas que usan las recetas en "ingredientes"
SPRITE_MINI_DE_INGREDIENTE_Y_CORTE = {
    (TOMATE, ENTERO): SPRITE_MINI_TOMATE,
    (TOMATE, CORTADO): SPRITE_MINI_TOMATE_CORTADO,
    (CEBOLLA, ENTERO): SPRITE_MINI_CEBOLLA,
    (CEBOLLA, CORTADO): SPRITE_MINI_CEBOLLA_CORTADA,
    (PATATA, ENTERO): SPRITE_MINI_PATATA,
    (PATATA, CORTADO): SPRITE_MINI_PATATA_CORTADA,
    (CHORIZO, ENTERO): SPRITE_MINI_CHORIZO,
    (CHORIZO, CORTADO): SPRITE_MINI_CHORIZO_CORTADO,
    (HUEVO, ENTERO): SPRITE_MINI_HUEVO,
}

# Aparato de la receta -> mini icono de 8 x 8 para las comandas
SPRITE_MINI_DE_APARATO = {
    BATIDORA: SPRITE_MINI_BATIDORA,
    SARTEN: SPRITE_MINI_SARTEN,
}

SPRITE_DE_INGREDIENTE_Y_CORTE = {
    (TOMATE, ENTERO): SPRITE_TOMATE,
    (TOMATE, CORTADO): SPRITE_TOMATE_CORTADO,
    (CEBOLLA, ENTERO): SPRITE_CEBOLLA,
    (CEBOLLA, CORTADO): SPRITE_CEBOLLA_CORTADA,
    (PATATA, ENTERO): SPRITE_PATATA,
    (PATATA, CORTADO): SPRITE_PATATA_CORTADA,
    (CHORIZO, ENTERO): SPRITE_CHORIZO,
    (CHORIZO, CORTADO): SPRITE_CHORIZO_CORTADO,
    (HUEVO, ENTERO): SPRITE_HUEVO,
}
# SONIDOS (número de sonido en Pyxel, del 0 al 63)

SONIDO_CORTAR = 0
SONIDO_BATIDORA = 1
SONIDO_SARTEN = 2
SONIDO_PREPARACION_LISTA = 3
SONIDO_PEDIDO_SERVIDO = 4
SONIDO_PEDIDO_PERDIDO = 5
CANAL_EFECTOS = 3  

TIEMPO_CORTAR = 2 * FPS          # fotogramas que el chef queda bloqueado al cortar    

# Solo para la versión de la pila con platos limitados (comentada en estacion.py)
# MAX_PLATOS = 8                  # platos que da la pila en cada servicio
