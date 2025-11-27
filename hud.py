import pygame
from config import *

def draw_game_hud(surface, font, small_font, score, lives, nickname):
    """dibuja el header: puntaje, vidas y nombre del jugador
    font, small_font: fuentes pasadas desde main
    score, lives, nickname: informacion a mostrar
    """
    # puntaje a la izquierda
    score_text = font.render(f"Puntaje: {score}", True, TEXT_COLOR)
    surface.blit(score_text, (20, 10))
    # vidas un poco mas a la derecha
    lives_text = font.render(f"Vidas: {lives}", True, TEXT_COLOR)
    surface.blit(lives_text, (200, 10))
    # nickname a la derecha
    nick_text = small_font.render(f"Jugador: {nickname}", True, TEXT_COLOR)
    surface.blit(nick_text, (WINDOW_WIDTH - 200, 15))

def get_mute_rect():
    """devuelve el rect del boton mute (no lo dibuja, solo informa la posicion)"""
    return pygame.Rect(WINDOW_WIDTH - 60, 10, 50, 30)

def is_mute_button_clicked(pos):
    """comprueba si la posicion pos (click) esta dentro del rect del boton mute"""
    return get_mute_rect().collidepoint(pos)