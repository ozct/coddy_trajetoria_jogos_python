import pygame as pg
import random

pg.init()
screen = pg.display.set_mode((1550, 480))
pg.display.set_caption("Catch the blocks")
clock = pg.time.Clock()

basket = pg.Rect(775, 700, 100, 20)
x, y = random.randint(10, 1540), 10

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        basket.x -=3
    if keys[pg.K_RIGHT]:
        basket.x += 3

    if keys[pg.K_SPACE]:
        if keys[pg.K_LEFT]:
            basket.x -= 3
        elif keys[pg.K_RIGHT]:
            basket.x += 3
    basket.clamp_ip(screen.get_rect())
    y += 3
    if y > 460:
        x, y = random.randint(10, 1540), 10

    y = max(0, min(y, (480 - 20)))

    screen.fill((30, 30, 46))
    pg.draw.rect(screen, (80, 160, 255), basket, border_radius=2)
    pg.draw.circle(screen, (235, 80, 80), (x, y), 20)

    pg.display.flip()
    clock.tick(60)
pg.quit()