"""
Гаев Дмитрий ИУ7-24Б
Лабораторная работа №5 'Анимация. Pygame'
"""
import pygame
from math import sin, cos, pi
from random import randint, randrange

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
SANDY_YELLOW = (210, 183, 115)
LIGHT_BLUE = (0, 191, 255)

COMET_RADIUS = 1
SUN_RADIUS = 100

def main():
    pygame.init()
    size = (SCREEN_WIDTH, SCREEN_HEIGHT)
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("Анимация")
    clock = pygame.time.Clock()
    FPS = 30

    planets = [
        [SCREEN_WIDTH // 12 * 5, SCREEN_HEIGHT // 2, BROWN, pi / 48, 10],
        [SCREEN_WIDTH // 24 * 9, SCREEN_HEIGHT // 2, SANDY_YELLOW, pi / 64, 15],
        [SCREEN_WIDTH // 3 * 1, SCREEN_HEIGHT // 2, LIGHT_BLUE, pi / 72, 20],
        [SCREEN_WIDTH // 24 * 7, SCREEN_HEIGHT // 2, RED, pi / 84, 20],
        [SCREEN_WIDTH // 4 * 1, SCREEN_HEIGHT // 2, BROWN, pi / 144, 50],
        [SCREEN_WIDTH // 24 * 4.5, SCREEN_HEIGHT // 2, SANDY_YELLOW, pi / 120, 40],
        [SCREEN_WIDTH // 8 * 1, SCREEN_HEIGHT // 2, BLUE, pi / 160, 35],
        [SCREEN_WIDTH // 12 * 1, SCREEN_HEIGHT // 2, GREEN, pi / 240, 30]
    ]
    comets = []
    for i in range(1000):
        comet = [randint(0, SCREEN_WIDTH), randint(0, SCREEN_HEIGHT), WHITE, randrange(-10, 10) / 10, randrange(-10, 10) / 10]
        comets.append(comet)

    is_running = True
    while is_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False

        screen.fill(BLACK)
        for comet in comets:
            draw_comet(screen, comet)
        draw_sun(screen)
        for planet in planets:
            draw_planet(screen, planet)
        pygame.display.flip()
        clock.tick(FPS)

def draw_sun(screen):
    pygame.draw.circle(screen, YELLOW, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), SUN_RADIUS)

def draw_planet(screen, planet):
    x, y, color, angle, radius = planet
    new_x, new_y = get_rotating_coords(x, y, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, angle)
    pygame.draw.circle(screen, color, (x, y), radius)
    planet[0] = new_x
    planet[1] = new_y

def draw_comet(screen, comet):
    x, y, color, dx, dy = comet
    if not (0 <= x + dx <= SCREEN_WIDTH):
        dx = -dx
        comet[3] = -dx
    if not (0 <= y + dy <= SCREEN_HEIGHT):
        dy = -dy
        comet[4] = -dy
    new_x = x + dx
    new_y = y + dy
    pygame.draw.circle(screen, color, (x, y), COMET_RADIUS)
    comet[0] = new_x
    comet[1] = new_y

def get_rotating_coords(x: float, y: float, center_x: float, center_y: float, a: float) -> (float, float):
    new_x = (x - center_x) * cos(a) - (y - center_y) * sin(a) + center_x
    new_y = (x - center_x) * sin(a) + (y - center_y) * cos(a) + center_y
    return new_x, new_y

if __name__ == "__main__":
    main()