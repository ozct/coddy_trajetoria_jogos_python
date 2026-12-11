import pygame as pg
import random

pg.init()
screen = pg.display.set_mode((1550, 770))
pg.display.set_caption("Catch the blocks")
clock = pg.time.Clock()

basket = pg.Rect(775, 700, 100, 20)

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
    basket.clamp_ip(screen.get_rect())

    screen.fill((30, 30, 46))
    pg.draw.rect(screen, (80, 160, 255), basket, border_radius=2)

    pg.display.flip()
    clock.tick(60)
pg.quit()