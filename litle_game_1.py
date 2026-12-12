import pygame as pg
from pygame import geometry
import random

pg.init()
screen = pg.display.set_mode((1550, 480))
pg.display.set_caption("Catch the blocks")
clock = pg.time.Clock()

font = pg.font.Font(None, 32)
score = 0
lives = 3

SPEED_UP = pg.USEREVENT + 1
fall_speed = 3
pg.time.set_timer(SPEED_UP, 10000)

basket = pg.Rect(775, 700, 100, 20)
# block = [random.randint(10, 1540), 10]
x, y = random.randint(10, 1540), 10
block = pg.geometry.Circle(x, y, 20)

paused = False

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_p:
                paused = not paused

            if event.key == pg.K_r and (lives == 0 or score == 10):
                score = 0
                lives = 3
                fall_speed = 3
                basket.x = 775
                block.x, block.y = random.randint(10, 470), -10

        elif event.type == SPEED_UP:
            fall_speed += 1

    if lives > 0 and score < 10 and not paused:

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
        # block.y += 3
        block.y += fall_speed

        if block.y > 470:
            block.x = random.randint(10, 1540)
            block.y = 10
            lives -= 1
        # block[1] += 3
        # if block[1] > 460:
        #     block[0], block[1] = random.randint(10, 1540), 10

        # block[1] = max(0, min(block[1], (480 - 10)))
        block.y = max(0, min(block.y, (480 - 10)))

        if block.colliderect(basket):
            # block[0], block[1] = random.randint(10, 1540), 10
            block.x, block.y = random.randint(10, 1540), 10
            score += 1

    screen.fill((30, 30, 46))
    pg.draw.rect(screen, (80, 160, 255), basket, border_radius=2)
    pg.draw.circle(screen, (235, 80, 80), block.center, 20)

    score_text = font.render(f"Score: {score}", True, (240, 240, 240))
    screen.blit(score_text, (10, 10))

    lives_text = font.render(f"Lives: {lives}", True, (240, 240, 240))
    screen.blit(lives_text, (10, 40))

    if lives == 0:
        text_over = font.render("Game Over!", True, (240, 240, 240))
        screen.blit(text_over, (700, 200))

        text_reinicio = font.render("Press R to restart", True, (240, 240, 240))
        screen.blit(text_reinicio, (700, 250))

    elif score == 10:
        text_win = font.render("You Win!", True, (240, 240, 240))
        screen.blit(text_win, (700, 200))

        text_reinicio = font.render("Press R to restart", True, (240, 240, 240))
        screen.blit(text_reinicio, (700, 250))

    elif paused:
        text_paused = font.render("Paused", True, (240, 240, 240))
        screen.blit(text_paused, (10, 70))

    pg.display.flip()
    clock.tick(60)
pg.quit()