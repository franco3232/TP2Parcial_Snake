# configuracion central del juego snake
# aca estan todos los valores que se usan en todo el proyecto
# si queres cambiar algo del juego, venis aca

# tamaño de cada celda de la grilla (en pixeles)
CELL_SIZE = 30

# ancho y alto de la grilla (en celdas, no pixeles)
GRID_WIDTH = 20
GRID_HEIGHT = 15

# tamaño de la ventana en pixeles
# se calcula multiplicando el tamaño de celda por la cantidad de celdas
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
# el alto tiene 50 pixeles extra para el header con el score y vidas
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT + 50

# fps del juego (frames por segundo)
# esto es la velocidad base, la dificultad lo modifica
FPS = 10

# dificultades disponibles y su velocidad en fps
# facil = lento (5 fps), normal = medio (10 fps), dificil = rapido (15 fps)
DIFICULTADES = {
    'facil': 5,
    'normal': 10,
    'dificil': 15
}

# vectores de direccion para mover la serpiente
# son tuplas (dx, dy) que se suman a la posicion actual
UP = (0, -1)      # arriba: no cambia x, baja y
DOWN = (0, 1)     # abajo: no cambia x, sube y
LEFT = (-1, 0)    # izquierda: baja x, no cambia y
RIGHT = (1, 0)    # derecha: sube x, no cambia y

# colores en formato RGB (0-255, 0-255, 0-255)
# son oscuros porque el juego tiene tema dark

# color del fondo principal
BACKGROUND_COLOR = (40, 40, 50)

# color del area donde juega (donde esta la grilla)
GAME_AREA_COLOR = (50, 50, 60)

# color de las lineas de la grilla
GRID_COLOR = (60, 60, 70)

# color verde de la serpiente (cuerpo)
SNAKE_COLOR = (0, 200, 50)

# color verde mas oscuro para el borde de la serpiente (resalte)
SNAKE_BORDER = (0, 150, 30)

# color blanco para los ojos de la serpiente
EYE_COLOR = (255, 255, 255)

# color negro para las pupilas de los ojos
PUPIL_COLOR = (0, 0, 0)

# color rojo para la lengua de la serpiente
TONGUE_COLOR = (255, 50, 50)

# color gris claro para todo el texto (puntaje, vidas, botones)
TEXT_COLOR = (220, 220, 220)

# color gris de los botones cuando no estan siendo tocados
BUTTON_COLOR = (100, 100, 120)

# color mas claro de los botones cuando el mouse esta encima (hover)
BUTTON_HOVER_COLOR = (150, 150, 170)