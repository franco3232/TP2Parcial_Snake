import pygame
import sys
from snake import Snake
from food import Food
from config import *
from menu import (mostrar_menu_principal, mostrar_menu_dificultad, 
                  pedir_nickname, mostrar_puntajes)
from hud import draw_game_hud, get_mute_rect, is_mute_button_clicked
from game_state import save_score, load_scores

# variables globales para los sonidos
eat_sound = None
death_sound = None

def cargar_sonidos():
    """carga los sonidos y la musica de fondo
    si falta algun archivo no rompe, usa None para los sonidos
    """
    global eat_sound, death_sound
    
    try:
        # carga la musica de fondo y la reproduce en loop infinito
        pygame.mixer.music.load('assets/musicadefondo.mp3')
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)  # -1 significa repetir infinito
    except Exception:
        print("aviso: no se cargo la musica de fondo")
    
    try:
        # sonido cuando come la manzana
        eat_sound = pygame.mixer.Sound('assets/manzanamordida.mp3')
        eat_sound.set_volume(0.5)
    except Exception:
        print("aviso: no se cargo sonido de comer")
        eat_sound = None
    
    try:
        # sonido cuando muere
        death_sound = pygame.mixer.Sound('assets/gameover.mp3')
        death_sound.set_volume(0.6)
    except Exception:
        print("aviso: no se cargo sonido de muerte")
        death_sound = None

def dibujar_juego(screen, font, small_font, snake, food, score, lives, nickname, game_over, muted):
    """dibuja toda la pantalla del juego
    
    screen: surface de pygame
    font, small_font: fuentes para dibujar texto
    snake, food: entidades del juego (objetos)
    score, lives, nickname: datos del jugador
    game_over: booleano para saber si termino
    muted: booleano para saber si el sonido esta apagado
    """
    # fondo de la pantalla
    screen.fill(BACKGROUND_COLOR)
    
    # area de juego con grilla
    game_area = pygame.Rect(0, 50, WINDOW_WIDTH, WINDOW_HEIGHT - 50)
    pygame.draw.rect(screen, GAME_AREA_COLOR, game_area)
    # lineas verticales
    for x in range(0, WINDOW_WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 50), (x, WINDOW_HEIGHT), 1)
    # lineas horizontales
    for y in range(50, WINDOW_HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WINDOW_WIDTH, y), 1)
    
    # dibujar la comida y la serpiente
    food.draw(screen)
    snake.draw(screen)
    
    # dibujar el hud con puntaje, vidas y nombre
    draw_game_hud(screen, font, small_font, score, lives, nickname)
    
    # dibujar boton mute en la esquina superior derecha
    button_rect = get_mute_rect()
    button_color = (100, 50, 50) if muted else (50, 100, 50)
    pygame.draw.rect(screen, button_color, button_rect, border_radius=5)
    pygame.draw.rect(screen, TEXT_COLOR, button_rect, 2, border_radius=5)
    text = small_font.render("ON" if not muted else "OFF", True, TEXT_COLOR)
    text_rect = text.get_rect(center=button_rect.center)
    screen.blit(text, text_rect)
    
    # si termino el juego, mostrar overlay y opciones
    if game_over:
        # overlay semi-transparente negro
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # textos de game over
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Puntaje: {score}", True, (255, 255, 255))
        restart_text = small_font.render("ESPACIO para reiniciar | ESC para menu", True, (150, 150, 150))
        
        screen.blit(game_over_text, (WINDOW_WIDTH // 2 - game_over_text.get_width() // 2, WINDOW_HEIGHT // 2 - 100))
        screen.blit(score_text, (WINDOW_WIDTH // 2 - score_text.get_width() // 2, WINDOW_HEIGHT // 2 - 30))
        screen.blit(restart_text, (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, WINDOW_HEIGHT // 2 + 30))
        
        # mostrar top 5 puntajes
        top_scores = load_scores()
        y_offset = WINDOW_HEIGHT // 2 + 100
        rank_title = small_font.render("TOP 5:", True, (0, 255, 0))
        screen.blit(rank_title, (WINDOW_WIDTH//2 - rank_title.get_width()//2, y_offset))
        y_offset += 30
        for i, (nick, pts) in enumerate(top_scores[:5], start=1):
            line = small_font.render(f"{i}. {nick} - {pts}", True, (200, 200, 200))
            screen.blit(line, (WINDOW_WIDTH//2 - line.get_width()//2, y_offset))
            y_offset += 25
    
    # actualizar pantalla
    pygame.display.flip()

def jugar(screen, font, small_font, clock, difficulty, nickname):
    """funcion principal del gameplay
    
    recibe la dificultad ('facil','normal''dificil) y el nickname
    mantiene el loop del juego hasta que vuelva al menu
    """
    global eat_sound, death_sound
    
    # inicializar entidades
    snake = Snake()
    food = Food()
    score = 0
    lives = 3
    game_over = False
    muted = False
    
    # fps segun la dificultad
    fps = DIFICULTADES[difficulty]
    
    playing = True
    while playing:
        # para detectar clicks
        mouse_pos = pygame.mouse.get_pos()
        
        # procesar eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # cierra completamente
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                # detectar click en boton mute
                if is_mute_button_clicked(event.pos):
                    muted = not muted
                    if muted:
                        try:
                            pygame.mixer.music.pause()
                        except Exception:
                            pass
                    else:
                        try:
                            pygame.mixer.music.unpause()
                        except Exception:
                            pass
            
            if event.type == pygame.KEYDOWN:
                if game_over:
                    # cuando termino el juego
                    if event.key == pygame.K_SPACE:
                        # reinicia la partida
                        snake = Snake()
                        food = Food()
                        score = 0
                        lives = 3
                        game_over = False
                    elif event.key == pygame.K_ESCAPE:
                        # vuelve al menu principal
                        return
                else:
                    # controles de la serpiente mientras juega
                    if event.key == pygame.K_UP and snake.direction != DOWN:
                        snake.direction = UP
                    elif event.key == pygame.K_DOWN and snake.direction != UP:
                        snake.direction = DOWN
                    elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                        snake.direction = LEFT
                    elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                        snake.direction = RIGHT
                    elif event.key == pygame.K_ESCAPE:
                        # escape para volver al menu
                        return
        
        # actualizar logica del juego si no esta terminado
        if not game_over:
            # mover la serpiente
            snake.move()
            
            # comprobar si comio comida
            if snake.get_head_pos() == food.position:
                snake.grow()
                # generar nueva comida sin que caiga en la serpiente
                food.randomize_position(snake.positions)
                score += 10
                # reproducir sonido si no esta muted
                if eat_sound and not muted:
                    try:
                        eat_sound.play()
                    except Exception:
                        pass
            
            # comprobar colisiones con paredes o consigo misma
            head_x, head_y = snake.get_head_pos()
            hit_wall = head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT
            hit_self = (len(snake.positions) > 4 and snake.get_head_pos() in snake.positions[1:])
            
            if hit_wall or hit_self:
                # pierde una vida
                lives -= 1
                if death_sound and not muted:
                    try:
                        death_sound.play()
                    except Exception:
                        pass
                
                if lives <= 0:
                    # termino el juego, guardar puntaje
                    game_over = True
                    save_score(nickname, score)
                else:
                    # resetear pero sin terminar
                    snake = Snake()
                    food = Food()
        
        # dibujar toda la pantalla
        dibujar_juego(screen, font, small_font, snake, food, score, lives, nickname, game_over, muted)
        # limitar fps segun dificultad
        clock.tick(fps)

def main_loop(screen, font, small_font, clock):
    """loop principal del juego
    maneja el menu y el flujo entre pantallas
    """
    running = True
    while running:
        # mostrar menu principal
        action = mostrar_menu_principal(screen, font, small_font, load_scores)
        
        if action == "start":
            # pedir seleccionar dificultad
            difficulty = mostrar_menu_dificultad(screen, font)
            if difficulty:
                # pedir nickname
                nickname = pedir_nickname(screen, font, small_font)
                if nickname:
                    # iniciar partida
                    jugar(screen, font, small_font, clock, difficulty, nickname)
        elif action == "exit":
            running = False
    
    # terminar
    pygame.quit()
    sys.exit()

def inicializar_pygame():
    """inicializa pygame y devuelve screen, clock y fuentes
    
    retorna tupla (screen, clock, font, small_font)
    """
    pygame.init()
    try:
        pygame.mixer.init()
    except Exception:
        print("aviso: no se pudo inicializar mixer de audio")
    
    # crear ventana
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake Game")
    
    # crear reloj para controlar fps
    clock = pygame.time.Clock()
    
    # crear fuentes
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    return screen, clock, font, small_font

if __name__ == "__main__":
    # inicializar pygame
    screen, clock, font, small_font = inicializar_pygame()
    # cargar sonidos
    cargar_sonidos()
    
    # arrancar loop principal
    main_loop(screen, font, small_font, clock)
