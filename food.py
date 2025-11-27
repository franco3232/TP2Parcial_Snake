import pygame
import random
from config import *

class Food:
    """la comida del juego, una manzana que aparece en posiciones aleatorias
    la serpiente come esto para crecer y sumar puntos
    """
    def __init__(self):
        # posicion inicial (se actualiza en randomize_position)
        self.position = (0, 0)
        # generar una posicion aleatoria valida
        self.randomize_position()
        # cargar la imagen de la manzana
        self.load_image()
    
    def load_image(self):
        """carga la imagen de la manzana desde assets
        la escala al tamaño de una celda menos 4 pixeles para que no toque los bordes
        """
        try:
            self.image = pygame.image.load('assets/manzana.png')
            # ajustar al tamaño de la celda (con padding de 2 pixeles de cada lado)
            self.image = pygame.transform.scale(self.image, (CELL_SIZE - 4, CELL_SIZE - 4))
        except Exception:
            # si no carga la imagen, crear un cuadrado rojo como placeholder
            print("aviso: no se cargo la imagen de la manzana")
            self.image = pygame.Surface((CELL_SIZE - 4, CELL_SIZE - 4))
            self.image.fill((200, 0, 0))  # rojo
    
    def randomize_position(self, snake_positions=None):
        """genera una nueva posicion aleatoria para la comida
        se asegura de que no caiga encima de la serpiente
        
        snake_positions: lista de posiciones ocupadas por la serpiente
                        si es None, se toma como lista vacia
        """
        if snake_positions is None:
            snake_positions = []
        
        # bucle infinito hasta encontrar una posicion valida
        while True:
            # generar posicion aleatoria en la grilla
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            self.position = (x, y)
            
            # si la posicion no esta ocupada por la serpiente, salir del loop
            if self.position not in snake_positions:
                break
    
    def draw(self, surface):
        """dibuja la manzana en la pantalla
        
        surface: superficie de pygame donde dibujar
        
        convierte la posicion de grilla a pixeles y dibuja la imagen
        el offset 50 es por el header del juego (hud)
        el +2 es para que quede centrada dentro de la celda
        """
        # convertir posicion de grilla a pixeles
        x = self.position[0] * CELL_SIZE + 2
        y = self.position[1] * CELL_SIZE + 50 + 2  # 50 de offset para el header
        
        # dibujar la imagen de la manzana en esa posicion
        surface.blit(self.image, (x, y))