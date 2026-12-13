from constantes import RECETAS,RECETA_GAZPACHO,RECETA_TORTILLA,RECETA_HUEVOS_ROTOS
import constantes
import pyxel
class Pedido: 
    def __init__(self,receta:dict):
        
        self.__receta= receta
        self.__tiempo_restante=receta["tiempo_limite"]
   
    @property
    def receta(self)->dict:
        return self.__receta   
    @property
    def tiempo_restante(self) -> int:
        return self.__tiempo_restante
    @property
    def caducado(self) -> bool:
        """True si al pedido ya no le queda tiempo"""
        return self.__tiempo_restante == 0
    
    @tiempo_restante.setter
    def tiempo_restante(self, tiempo: int):
        if not isinstance(tiempo, int):
            raise TypeError("tiempo restante debe ser un entero")
        elif tiempo < 0:
            raise ValueError("tiempo restante no puede ser negativo")
        else:
            self.__tiempo_restante = tiempo
    @receta.setter    
    def receta(self,receta):
        for rec in RECETAS:
            if receta == rec["nombre"] or receta == rec:
                self.__receta = rec               
            else:
                raise ValueError(f"Receta desconocida: {receta}")
            
    def actualizar(self):
        """Resta un fotograma a la cuenta atrás sin bajar de 0."""
        if self.__tiempo_restante > 0:
            self.__tiempo_restante = self.__tiempo_restante - 1
        
    
    def dibujar(self, x: int):   
        """Pinta la comanda en su hueco, que empieza en la x indicada.
        """
        ##Borde del hueco
        pyxel.rectb(x, 0, constantes.ANCHO_COMANDA,
                    constantes.ALTO_TABLERO_COMANDAS,
                    constantes.COLOR_BORDE_COMANDAS)
        ##Icono del plato terminado (16 x 16), centrado en vertical
        sprite_plato = constantes.SPRITE_PLATO_DE_RECETA[self.__receta["nombre"]]
        pyxel.blt(x + 2, 8, *sprite_plato, constantes.COLOR_TRANSPARENTE)
        
        ##Ingredientes: un dibujito de 8x8 por ingrediente
        x_icono = x + 20
        for ingrediente in self.__receta["ingredientes"]:
            nombre = ingrediente[0]        # cada ingrediente es (nombre, estado)
            sprite_mini = constantes.SPRITE_MINI_DE_INGREDIENTE[nombre]
            pyxel.blt(x_icono, 6, *sprite_mini, constantes.COLOR_TRANSPARENTE)
            x_icono = x_icono + 9
       
       
        #Tiempo restante
        segundos_totales = self.__tiempo_restante // constantes.FPS
        minutos = segundos_totales // 60
        segundos = segundos_totales % 60
        if segundos < 10:
            texto = f"{minutos}:0{segundos}"
        else:
            texto = f"{minutos}:{segundos}"

        if segundos_totales <= constantes.SEGUNDOS_URGENTE:
            color = constantes.COLOR_TEXTO_URGENTE
        else:
            color = constantes.COLOR_TEXTO
        pyxel.text(x + 20, 18, texto, color)         