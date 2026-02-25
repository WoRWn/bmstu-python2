"""
Гаев Дмитрий ИУ7-24Б
РК 2 питон
Вариант 2
Теоретические вопросы:

1. При использовании метода наименее значащих битов для сокрытия одного символа требуется 3 пикселя: 1 символ это 8 бит,
    в каждый пиксель в R, G и B записывается по одному биту. 5 * 8 / 3 = 13 символов.

2. Массив arr, длина M
M = len(arr)

for i in range(0, M):
    for j in range(i + 1, M):
     for k in range(j + 1, M):
        print(arr[i], arr[j], arr[k])
"""

import pygame
from random import randint
from math import pi

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
R = 20
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
START_SPHERE = 50
dx = 0.05

def main():
    pygame.init()
    size = (SCREEN_WIDTH, SCREEN_HEIGHT)
    screen = pygame.display.set_mode(size)

    center = [START_SPHERE, SCREEN_HEIGHT / 2 - R]

    obstacles = []
    create_obstacles(obstacles)

    bg_x = 0

    is_on_obstacle = False
    cur_obstacle_r = 0
    cur_obstacle_x = 0

    is_running = True
    while is_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False

        for x, r in obstacles:
            if x - bg_x - r <= center[0] + R <= x - bg_x + r:
                is_on_obstacle = True
                cur_obstacle_r = r
                cur_obstacle_x = x - bg_x
                break
        else:
            is_on_obstacle = False

        if is_on_obstacle:
            rel_x = center[0] - cur_obstacle_x
            center[1] = SCREEN_HEIGHT / 2 - ((cur_obstacle_r + R)**2 - rel_x**2)**0.5
        else:
            center[1] = SCREEN_HEIGHT / 2 - R

        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, SCREEN_HEIGHT / 2), (SCREEN_WIDTH, SCREEN_HEIGHT / 2))
        draw_sphere(screen, center)
        for obstacle in obstacles:
            update_obstacle(obstacle)
            draw_obstacle(screen, obstacle)

        pygame.display.flip()
    pygame.quit()

def draw_sphere(screen, center):
    pygame.draw.circle(screen, GREEN, center, R)

def draw_obstacle(screen, obstacle):
    x = obstacle[0]
    r = obstacle[1]
    pygame.draw.arc(screen, RED, (x - r, SCREEN_HEIGHT // 2 - r, 2 * r, 2 * r), 0, pi)

def create_obstacles(obstacles):
    cur_x = START_SPHERE + 5 * R
    while cur_x < SCREEN_WIDTH * 3:
        r = randint(2 * R, 10 * R)
        dist = randint(2 * R, 5 * R)
        obstacles.append([cur_x + r, r])
        cur_x += dist + 2 * r

def update_obstacle(obstacle):
    obstacle[0] -= dx

if __name__ == "__main__":
    main()
