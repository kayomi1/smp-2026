"""Робота 13: проста гра — гравець, ворог, зіткнення, рахунок.

Потрібен pygame-ce:  python -m pip install pygame-ce
Запуск:     python praktyka/13-hra/hra.py
Перевірка:  python praktyka/13-hra/perevir.py
"""
import random
import pygame

SHYRYNA, VYSOTA = 640, 480

pygame.init()
ekran = pygame.display.set_mode((SHYRYNA, VYSOTA))
pygame.display.set_caption("Моя гра")
hodynnyk = pygame.time.Clock()
shryft = pygame.font.SysFont("arial", 24)

gravets = pygame.Rect(300, 400, 40, 40)
vorog = pygame.Rect(100, 100, 30, 30)
shvydkist_voroga = 3
rakhunok = 0

pratsiuie = True
while pratsiuie:
    # 1. ввід
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False
    klavishi = pygame.key.get_pressed()
    if klavishi[pygame.K_LEFT] or klavishi[pygame.K_a]:
        gravets.x -= 5
    if klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]:
        gravets.x += 5
    if klavishi[pygame.K_UP] or klavishi[pygame.K_w]:
        gravets.y -= 5
    if klavishi[pygame.K_DOWN] or klavishi[pygame.K_s]:
        gravets.y += 5
    gravets.clamp_ip(ekran.get_rect())

    # 2. оновити стан
    vorog.x += shvydkist_voroga
    if vorog.right > SHYRYNA or vorog.left < 0:
        shvydkist_voroga = -shvydkist_voroga
    if gravets.colliderect(vorog):
        rakhunok += 1
        vorog.topleft = (random.randint(0, SHYRYNA - 30), random.randint(0, VYSOTA - 30))

    # 3. намалювати кадр
    ekran.fill((30, 30, 40))
    pygame.draw.rect(ekran, (0, 200, 100), gravets)
    pygame.draw.rect(ekran, (200, 50, 50), vorog)
    ekran.blit(shryft.render(f"Рахунок: {rakhunok}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()

    # 4. темп
    hodynnyk.tick(60)

pygame.quit()
