import pygame
import sys
from config import *

def crear_boton(x, y, width, height, text):
    """crea un diccionario que representa un boton
    devuelve un dict con rect, text, font, hover
    """
    return {
        'rect': pygame.Rect(x, y, width, height),
        'text': text,
        'is_hovered': False
    }

def dibujar_boton(surface, font, boton):
    """dibuja un boton en la surface
    cambia color si esta en hover
    """
    # color segun si esta en hover
    color = BUTTON_HOVER_COLOR if boton['is_hovered'] else BUTTON_COLOR
    # fondo redondeado
    pygame.draw.rect(surface, color, boton['rect'], border_radius=5)
    # borde
    pygame.draw.rect(surface, TEXT_COLOR, boton['rect'], 2, border_radius=5)
    
    # texto centrado
    text_surf = font.render(boton['text'], True, TEXT_COLOR)
    text_rect = text_surf.get_rect(center=boton['rect'].center)
    surface.blit(text_surf, text_rect)

def boton_clickeado(boton, pos):
    """devuelve True si la posicion pos esta dentro del rect del boton"""
    return boton['rect'].collidepoint(pos)

def actualizar_hover(boton, pos):
    """actualiza si el boton esta en hover segun la posicion del mouse"""
    boton['is_hovered'] = boton['rect'].collidepoint(pos)

def mostrar_menu_principal(screen, font, small_font, load_scores_func):
    """muestra el menu principal con botones de comenzar, puntajes y salir
    
    devuelve "start" si se clickea comenzar, "exit" si se clickea salir
    """
    # crear botones
    btn_start = crear_boton(WINDOW_WIDTH//2 - 75, 250, 150, 50, "COMENZAR")
    btn_scores = crear_boton(WINDOW_WIDTH//2 - 75, 320, 150, 50, "PUNTAJES")
    btn_exit = crear_boton(WINDOW_WIDTH//2 - 75, 390, 150, 50, "SALIR")
    botones = [btn_start, btn_scores, btn_exit]
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        # actualizar hover para cada boton
        for btn in botones:
            actualizar_hover(btn, mouse_pos)
        
        # limpiar pantalla
        screen.fill((0, 0, 0))
        # titulo
        title_text = font.render("Snake game", True, (0, 255, 0))
        screen.blit(title_text, (WINDOW_WIDTH//2 - title_text.get_width()//2, 80))
        
        # mostrar top 5 scores
        try:
            top_scores = load_scores_func()
        except Exception:
            top_scores = []
        rank_title = small_font.render("Top 5:", True, (255, 255, 255))
        screen.blit(rank_title, (WINDOW_WIDTH//2 - rank_title.get_width()//2, 140))
        y_offset = 170
        for i, (nick, pts) in enumerate(top_scores[:5], start=1):
            line = small_font.render(f"{i}. {nick} - {pts}", True, (200, 200, 200))
            screen.blit(line, (WINDOW_WIDTH//2 - line.get_width()//2, y_offset))
            y_offset += 25
        
        # dibujar botones
        for btn in botones:
            dibujar_boton(screen, font, btn)
        
        pygame.display.flip()
        
        # eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if boton_clickeado(btn_start, event.pos):
                    return "start"
                elif boton_clickeado(btn_scores, event.pos):
                    # abrir pantalla de puntajes
                    mostrar_puntajes(screen, font, small_font, load_scores_func)
                elif boton_clickeado(btn_exit, event.pos):
                    return "exit"

def mostrar_puntajes(screen, font, small_font, load_scores_func):
    """muestra la pantalla de todos los puntajes
    tiene un boton volver para regresar al menu
    """
    btn_back = crear_boton(WINDOW_WIDTH//2 - 75, WINDOW_HEIGHT - 80, 150, 50, "VOLVER")
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        actualizar_hover(btn_back, mouse_pos)
        
        # pantalla
        screen.fill((0, 0, 0))
        title_text = font.render("puntajes", True, (0, 255, 0))
        screen.blit(title_text, (WINDOW_WIDTH//2 - title_text.get_width()//2, 50))
        
        # cargar y mostrar puntajes
        try:
            top_scores = load_scores_func()
        except Exception:
            top_scores = []
        
        y_offset = 150
        if top_scores:
            for i, (nick, pts) in enumerate(top_scores, start=1):
                line = small_font.render(f"{i}. {nick} - {pts}", True, (200, 200, 200))
                screen.blit(line, (WINDOW_WIDTH//2 - line.get_width()//2, y_offset))
                y_offset += 30
        else:
            no_scores = small_font.render("No Hay puntajes aun", True, (150, 150, 150))
            screen.blit(no_scores, (WINDOW_WIDTH//2 - no_scores.get_width()//2, 200))
        
        # boton volver
        dibujar_boton(screen, small_font, btn_back)
        pygame.display.flip()
        
        # eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                if boton_clickeado(btn_back, event.pos):
                    return

def mostrar_menu_dificultad(screen, font):
    """pantalla para elegir dificultad
    devuelve 'facil', 'normal', 'dificil' o None
    """
    btn_easy = crear_boton(WINDOW_WIDTH//2 - 75, 200, 150, 50, "FACIL")
    btn_normal = crear_boton(WINDOW_WIDTH//2 - 75, 280, 150, 50, "NORMAL")
    btn_hard = crear_boton(WINDOW_WIDTH//2 - 75, 360, 150, 50, "DIFICIL")
    botones = [btn_easy, btn_normal, btn_hard]
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        for btn in botones:
            actualizar_hover(btn, mouse_pos)
        
        screen.fill((0, 0, 0))
        title_text = font.render("Selecciona dificultad", True, (0, 255, 0))
        screen.blit(title_text, (WINDOW_WIDTH//2 - title_text.get_width()//2, 80))
        
        for btn in botones:
            dibujar_boton(screen, font, btn)
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.MOUSEBUTTONDOWN:
                if boton_clickeado(btn_easy, event.pos):
                    return 'facil'
                elif boton_clickeado(btn_normal, event.pos):
                    return 'normal'
                elif boton_clickeado(btn_hard, event.pos):
                    return 'dificil'

def pedir_nickname(screen, font, small_font):
    """pantalla simple para que el jugador ingrese su nickname
    max 12 caracteres
    devuelve el nickname o None
    """
    nickname = ""
    
    while True:
        screen.fill((0, 0, 0))
        title_text = font.render("Ingresa tu nickname:", True, (255, 255, 255))
        screen.blit(title_text, (WINDOW_WIDTH//2 - title_text.get_width()//2, WINDOW_HEIGHT//2 - 50))
        
        # mostrar lo que escribio con cursor
        input_text = font.render(nickname + "|", True, (0, 255, 0))
        screen.blit(input_text, (WINDOW_WIDTH//2 - input_text.get_width()//2, WINDOW_HEIGHT//2))
        
        hint_text = small_font.render("Maximo 12 caracteres - ENTER para continuar", True, (150, 150, 150))
        screen.blit(hint_text, (WINDOW_WIDTH//2 - hint_text.get_width()//2, WINDOW_HEIGHT//2 + 50))
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and nickname.strip() != "":
                    # si presiono enter y hay algo escrito, devuelve
                    return nickname
                elif event.key == pygame.K_BACKSPACE:
                    # si presiono backspace, borra el ultimo caracter
                    nickname = nickname[:-1]
                else:
                    # agregar caracter si no supera el limite
                    if len(nickname) < 12:
                        nickname += event.unicode