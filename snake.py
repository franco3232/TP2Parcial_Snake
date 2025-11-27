import pygame
from config import *

class Snake:
    """la serpiente del juego
    tiene posiciones, direccion y puede crecer
    """
    def __init__(self):
        # empieza en el centro con una sola posicion
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        # direccion inicial hacia la derecha
        self.direction = RIGHT
        # bandera para saber si tiene que crecer en el proximo move
        self.grow_next = False
    
    def get_head_pos(self):
        """devuelve la posicion de la cabeza (primer elemento)"""
        return self.positions[0]
    
    def move(self):
        """mueve la serpiente en la direccion actual
        agrega una nueva cabeza y quita la cola si no esta creciendo
        """
        # obtener la cabeza actual
        head_x, head_y = self.get_head_pos()
        # obtener el vector de direccion (dx, dy)
        dir_x, dir_y = self.direction
        # calcular la nueva cabeza
        new_head = (head_x + dir_x, head_y + dir_y)
        
        # insertar la nueva cabeza al principio
        self.positions.insert(0, new_head)
        
        # si no va a crecer, quitar la cola para mantener el tamaño
        if not self.grow_next:
            self.positions.pop()
        else:
            # si tiene que crecer, no quitar nada y marcar que ya creció
            self.grow_next = False
    
    def grow(self):
        """marca la serpiente para que crezca en el proximo move"""
        self.grow_next = True
    
    def draw_eyes(self, surface, x, y, direction):
        """dibuja los ojos de la serpiente segun la direccion que mira
        
        surface: donde dibujar
        x, y: posicion del segmento (esquina superior izquierda)
        direction: tupla con la direccion (UP, DOWN, LEFT, RIGHT)
        
        dibuja dos ojos blancos con pupilas negras apuntando hacia donde va
        """
        # tamaño de los ojos y pupilas
        eye_radius = 3
        pupil_radius = 2
        
        # segun la direccion, posicionar los ojos
        if direction == UP:
            # ojos arriba, pupilas apuntan hacia arriba
            eye1_pos = (x + 8, y + 8)
            eye2_pos = (x + 22, y + 8)
            pupil_offset = (0, -1)
        elif direction == DOWN:
            # ojos abajo, pupilas apuntan hacia abajo
            eye1_pos = (x + 8, y + 22)
            eye2_pos = (x + 22, y + 22)
            pupil_offset = (0, 1)
        elif direction == LEFT:
            # ojos a los lados izquierdo, pupilas apuntan hacia izquierda
            eye1_pos = (x + 8, y + 8)
            eye2_pos = (x + 8, y + 22)
            pupil_offset = (-1, 0)
        else:  # RIGHT
            # ojos a los lados derecho, pupilas apuntan hacia derecha
            eye1_pos = (x + 22, y + 8)
            eye2_pos = (x + 22, y + 22)
            pupil_offset = (1, 0)
        
        # dibujar los ojos blancos (los circulos grandes)
        pygame.draw.circle(surface, EYE_COLOR, eye1_pos, eye_radius)
        pygame.draw.circle(surface, EYE_COLOR, eye2_pos, eye_radius)
        
        # dibujar las pupilas negras (desplazadas segun la direccion)
        pupil1_pos = (eye1_pos[0] + pupil_offset[0], eye1_pos[1] + pupil_offset[1])
        pupil2_pos = (eye2_pos[0] + pupil_offset[0], eye2_pos[1] + pupil_offset[1])
        pygame.draw.circle(surface, PUPIL_COLOR, pupil1_pos, pupil_radius)
        pygame.draw.circle(surface, PUPIL_COLOR, pupil2_pos, pupil_radius)
    
    def draw_tongue(self, surface, x, y, direction):
        """dibuja la lengua bifurcada de la serpiente segun hacia donde va
        
        surface: donde dibujar
        x, y: posicion del segmento (esquina superior izquierda)
        direction: tupla con la direccion (UP, DOWN, LEFT, RIGHT)
        
        dibuja una lengua roja con dos puntas que sale de la cabeza
        """
        # tamaño de la lengua
        tongue_width = 3
        tongue_length = 10
        
        # segun la direccion, posicionar la lengua
        if direction == UP:
            # lengua hacia arriba desde la cabeza
            start_pos = (x + CELL_SIZE // 2, y)
            end_pos = (x + CELL_SIZE // 2, y - tongue_length)
            fork_left = (x + CELL_SIZE // 2 - 3, y - tongue_length)
            fork_right = (x + CELL_SIZE // 2 + 3, y - tongue_length)
        elif direction == DOWN:
            # lengua hacia abajo desde la cabeza
            start_pos = (x + CELL_SIZE // 2, y + CELL_SIZE)
            end_pos = (x + CELL_SIZE // 2, y + CELL_SIZE + tongue_length)
            fork_left = (x + CELL_SIZE // 2 - 3, y + CELL_SIZE + tongue_length)
            fork_right = (x + CELL_SIZE // 2 + 3, y + CELL_SIZE + tongue_length)
        elif direction == LEFT:
            # lengua hacia izquierda desde la cabeza
            start_pos = (x, y + CELL_SIZE // 2)
            end_pos = (x - tongue_length, y + CELL_SIZE // 2)
            fork_left = (x - tongue_length, y + CELL_SIZE // 2 - 3)
            fork_right = (x - tongue_length, y + CELL_SIZE // 2 + 3)
        else:  # RIGHT
            # lengua hacia derecha desde la cabeza
            start_pos = (x + CELL_SIZE, y + CELL_SIZE // 2)
            end_pos = (x + CELL_SIZE + tongue_length, y + CELL_SIZE // 2)
            fork_left = (x + CELL_SIZE + tongue_length, y + CELL_SIZE // 2 - 3)
            fork_right = (x + CELL_SIZE + tongue_length, y + CELL_SIZE // 2 + 3)
        
        # dibujar la linea principal de la lengua
        pygame.draw.line(surface, TONGUE_COLOR, start_pos, end_pos, tongue_width)
        # dibujar las dos puntas de la bifurcacion
        pygame.draw.line(surface, TONGUE_COLOR, end_pos, fork_left, 2)
        pygame.draw.line(surface, TONGUE_COLOR, end_pos, fork_right, 2)
    
    def draw(self, surface):
        """dibuja toda la serpiente en la surface
        cada segmento es un cuadrado redondeado
        la cabeza (primer segmento) tiene ojos y lengua
        
        surface: donde dibujar
        """
        for i, pos in enumerate(self.positions):
            # convertir posicion de grilla a pixeles
            x = pos[0] * CELL_SIZE
            y = pos[1] * CELL_SIZE + 50  # offset 50 para el header
            
            # dibujar el segmento como un cuadrado redondeado
            rect = pygame.Rect(x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
            # fondo del segmento
            pygame.draw.rect(surface, SNAKE_COLOR, rect, border_radius=5)
            # borde mas oscuro para resaltar
            pygame.draw.rect(surface, SNAKE_BORDER, rect, 2, border_radius=5)
            
            # si es la cabeza (indice 0), dibujar accesorios especiales
            if i == 0:
                # dibujar la lengua bifurcada
                self.draw_tongue(surface, x, y, self.direction)
                # dibujar los ojos
                self.draw_eyes(surface, x, y, self.direction)