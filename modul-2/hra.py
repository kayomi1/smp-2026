"""
Гра «Гонка: ухиляйся від перешкод».
Індивідуальна робота модуля 2, Варіант Б — застосунок на PyGame.

Управління:
    Стрілка вліво / вправо — рух машинки.
    ПРОБІЛ — грати знову (після зіткнення).
    ВИХІД (ESC) — вийти з гри.

Запуск: python hra.py   (потрібен pygame: pip install pygame)
"""

import os
import random
import pygame

pygame.init()

# Налаштування вікна (макет)
WIDTH, HEIGHT = 640, 480
FPS = 60

# Кольори у форматі RGB
BACKGROUND = (40, 40, 40)      # асфальт
ROAD_LINE = (120, 120, 120)    # розмітка дороги
PLAYER_COLOR = (60, 140, 240)  # синя машинка гравця
OBSTACLE_COLOR = (230, 60, 60)  # червоні перешкоди
TEXT_COLOR = (240, 240, 240)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("RacerGame")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 26)
big_font = pygame.font.SysFont("arial", 44)

RECORD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "record.txt")

# Стани гри
STATE_MENU = 0
STATE_PLAYING = 1
STATE_GAME_OVER = 2


def load_record():
    """Зчитати рекорд із файлу."""
    try:
        with open(RECORD_FILE, "r", encoding="utf-8") as file:
            text = file.read().strip()
            return int(text) if text else 0
    except (FileNotFoundError, ValueError):
        return 0


def save_record(value):
    """Зберегти новий рекорд у файл."""
    with open(RECORD_FILE, "w", encoding="utf-8") as file:
        file.write(str(value))


def spawn_obstacle():
    """Створити нову перешкоду з випадковим розміром і позицією."""
    width = random.randint(35, 65)
    height = random.randint(30, 45)
    x = random.randint(0, WIDTH - width)
    return pygame.Rect(x, -height, width, height)


def spawn_obstacles():
    """Створити одну або дві перешкоди."""
    obstacles = [spawn_obstacle()]
    if random.random() < 0.3:           # 30% ймовірність появи другої машинки
        second = spawn_obstacle()
        second.x = random.randint(0, WIDTH - second.width)  # щоб не накладалися
        obstacles.append(second)
    return obstacles


def reset_game():
    """Почати гру заново."""
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 40)
    obstacles = []
    score = 0
    obstacle_speed = 5.0
    spawn_timer = 0
    line_offset = 0                      # зсув розмітки дороги
    spawn_interval = 900                 # мс між появи машинок
    return player, obstacles, score, obstacle_speed, spawn_timer, line_offset, spawn_interval


# Початковий стан
player, obstacles, score, obstacle_speed, spawn_timer, line_offset, spawn_interval = reset_game()
record = load_record()

state = STATE_MENU

running = True
while running:
    # 1. Обробка подій
    for event in pygame.event.get():
        if event.type == pygame.QUIT:          # закрили вікно хрестиком
            running = False
        elif event.type == pygame.KEYDOWN:
            if state == STATE_MENU:
                if event.key == pygame.K_RETURN:   # Enter — почати гру
                    player, obstacles, score, obstacle_speed, spawn_timer, line_offset, spawn_interval = reset_game()
                    state = STATE_PLAYING
                elif event.key == pygame.K_ESCAPE: # Esc — вийти
                    running = False
            elif state == STATE_PLAYING:
                if event.key == pygame.K_ESCAPE:   # клавіша ВИХІД
                    running = False
            elif state == STATE_GAME_OVER:
                if event.key == pygame.K_RETURN:   # Enter — грати знову
                    player, obstacles, score, obstacle_speed, spawn_timer, line_offset, spawn_interval = reset_game()
                    state = STATE_PLAYING
                elif event.key == pygame.K_ESCAPE: # Esc — вийти
                    running = False

    if state == STATE_PLAYING:
        # 2. Рух гравця (стан клавіатури кожен кадр)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= 6
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += 6

        # 3. Анімація розмітки дороги: лінія по центру рухається вниз
        line_offset += obstacle_speed * 2
        if line_offset >= 100:
            line_offset = 0

        # 4. Спавн перешкод: одна або дві машинки одночасно
        spawn_timer += clock.get_time()
        if spawn_timer >= spawn_interval:
            spawn_timer = 0
            obstacles.extend(spawn_obstacles())
            spawn_interval = max(400, spawn_interval - 5)

        # 5. Рух перешкод і перевірка зіткнення
        for obstacle in obstacles[:]:
            obstacle.y += obstacle_speed
            if obstacle.top > HEIGHT:
                obstacles.remove(obstacle)
                score += 1
            if player.colliderect(obstacle):
                state = STATE_GAME_OVER
                if score > record:
                    record = score
                    save_record(record)

        # 6. Плавне прискорення гри з часом 
        obstacle_speed += 0.002

    # 7. Малювання одного кадра
    screen.fill(BACKGROUND)

    if state == STATE_MENU:
        title = big_font.render("RacerGame", True, TEXT_COLOR)
        hint1 = font.render("ENTER — почати гру", True, TEXT_COLOR)
        hint2 = font.render("ESC — вийти", True, TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
        screen.blit(hint1, hint1.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10)))
        screen.blit(hint2, hint2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))
    else:
        # лінія розмітки дороги по центру (рухається завдяки line_offset)
        for y in range(-60 + int(line_offset), HEIGHT, 100):
            pygame.draw.rect(screen, ROAD_LINE, (WIDTH // 2 - 5, y, 10, 60))

        pygame.draw.rect(screen, PLAYER_COLOR, player)     # машинка гравця
        for obstacle in obstacles:
            pygame.draw.rect(screen, OBSTACLE_COLOR, obstacle)  # перешкоди

        # шаблон рядка з рахунком
        score_text = font.render(f"Рахунок: {score}   Рекорд: {record}", True, TEXT_COLOR)
        screen.blit(score_text, (15, 15))

        if state == STATE_GAME_OVER:
            over_text = big_font.render("ЗІТКНЕННЯ! ГРУ ЗАВЕРШЕНО", True, TEXT_COLOR)
            hint_text = font.render("ENTER — грати знову   ESC — вийти", True, TEXT_COLOR)
            screen.blit(over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)))
            screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
