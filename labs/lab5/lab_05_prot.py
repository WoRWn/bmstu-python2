import pygame
from math import sqrt, pi, sin, cos

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

A = 150
T = [700, 500]
ANGLE = pi / 48

HEIGHT = sqrt(A**2 - (A / 2)**2)

def main():
    pygame.init()
    size = (SCREEN_WIDTH, SCREEN_HEIGHT)
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("Анимация")
    clock = pygame.time.Clock()
    FPS = 30

    triangles = [
        [T, [T[0] + A / 2, T[1] - HEIGHT], [T[0] + A, T[1]]],
        [[T[0], T[1] - HEIGHT * 2 / 3], [T[0] + A / 2, T[1] - HEIGHT * 5 / 3], [T[0] + A, T[1] - HEIGHT * 2 / 3]],
        [[T[0], T[1] - HEIGHT * 4 / 3], [T[0] + A / 2, T[1] - HEIGHT * 7 / 3], [T[0] + A, T[1] - HEIGHT * 4 / 3]]
    ]

    is_running = True
    while is_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
        screen.fill(WHITE)

        draw_spruce(screen, triangles)

        pygame.display.flip()
        clock.tick(FPS)

def draw_spruce(screen, triangles):
    for i in range(3):
        x, y = get_rotating_coords(*triangles[0][i], *T)
        triangles[0][i][0] = x
        triangles[0][i][1] = y
    draw_triangle(screen, triangles[0])
    for i in range(3):
        x, y = get_rotating_coords(*triangles[1][i], *T)
        triangles[1][i][0] = x
        triangles[1][i][1] = y
    draw_triangle(screen, triangles[1])
    for i in range(3):
        x, y = get_rotating_coords(*triangles[2][i], *T)
        triangles[2][i][0] = x
        triangles[2][i][1] = y
    draw_triangle(screen, triangles[2])

def draw_triangle(screen, dots):
    pygame.draw.polygon(screen, GREEN, dots)

def get_rotating_coords(x: float, y: float, center_x: float, center_y: float) -> (float, float):
    new_x = (x - center_x) * cos(ANGLE) - (y - center_y) * sin(ANGLE) + center_x
    new_y = (x - center_x) * sin(ANGLE) + (y - center_y) * cos(ANGLE) + center_y
    return new_x, new_y

if __name__ == "__main__":
    main()