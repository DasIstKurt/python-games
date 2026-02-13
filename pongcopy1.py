import pygame
import sys
import random

pygame.init()

# ========= GRUNDKONFIG =========
WIDTH, HEIGHT = 1400, 1000
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

FPS = 60
CLOCK = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

FONT = pygame.font.SysFont("arial", 32)
BIG_FONT = pygame.font.SysFont("arial", 48)

# ========= PADDLE =========
PADDLE_WIDTH = 20
PADDLE_HEIGHT = 200
BASE_PADDLE_SPEED = 10   # Basiswert – wird mit speed_multiplier multipliziert

paddle1 = pygame.Rect(50, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
paddle2 = pygame.Rect(WIDTH - 50 - PADDLE_WIDTH, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)

# ========= BALL =========
BALL_SIZE = 40
ball = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, HEIGHT // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE)
# Basis-Ballgeschwindigkeit, wir merken uns die Basen getrennt
BASE_BALL_SPEED_X = 6
BASE_BALL_SPEED_Y = 6
ball_speed_x = BASE_BALL_SPEED_X * random.choice((1, -1))
ball_speed_y = BASE_BALL_SPEED_Y * random.choice((1, -1))

# ========= SCORE =========
score_left = 0
score_right = 0
WIN_SCORE = 11

# ========= TURBO =========
speed_multiplier = 1  # 1 = normal, 2 = doppelt


def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    # beim Reset wieder mit Basisgeschwindigkeit, aber * aktuellem multiplier
    direction_x = random.choice((1, -1))
    direction_y = random.choice((1, -1))
    ball_speed_x = BASE_BALL_SPEED_X * direction_x * speed_multiplier
    ball_speed_y = BASE_BALL_SPEED_Y * direction_y * speed_multiplier


def apply_speed_multiplier():
    """Ballgeschwindigkeit an aktuellen multiplier anpassen, ohne Richtung zu verlieren."""
    global ball_speed_x, ball_speed_y
    # Vorzeichen merken
    sign_x = 1 if ball_speed_x >= 0 else -1
    sign_y = 1 if ball_speed_y >= 0 else -1
    ball_speed_x = BASE_BALL_SPEED_X * speed_multiplier * sign_x
    ball_speed_y = BASE_BALL_SPEED_Y * speed_multiplier * sign_y


def draw_window():
    WIN.fill(BLACK)

    # Mittellinie
    for y in range(0, HEIGHT, 20):
        pygame.draw.rect(WIN, WHITE, (WIDTH // 2 - 2, y, 4, 10))

    pygame.draw.rect(WIN, WHITE, paddle1)
    pygame.draw.rect(WIN, WHITE, paddle2)
    pygame.draw.ellipse(WIN, WHITE, ball)

    score_text = FONT.render(f"{score_left}   :   {score_right}", True, WHITE)
    WIN.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    # Kleiner Hinweis für Turbo
    turbo_text = FONT.render(f"Speed x{speed_multiplier}", True, WHITE)
    WIN.blit(turbo_text, (20, 20))

    pygame.display.flip()


def show_winner(text):
    WIN.fill(BLACK)
    win_text = BIG_FONT.render(text, True, WHITE)
    info_text = FONT.render("Drücke eine Taste, um weiterzuspielen", True, WHITE)
    WIN.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2 - 60))
    WIN.blit(info_text, (WIDTH // 2 - info_text.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                waiting = False


def main():
    global score_left, score_right
    global ball_speed_x, ball_speed_y
    global speed_multiplier

    running = True
    while running:
        CLOCK.tick(FPS)

        # ========== EVENTS ==========
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Taste L -> Speed umschalten
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_l:
                    # toggeln zwischen 1 und 2
                    speed_multiplier = 5 if speed_multiplier == 1 else 1
                    apply_speed_multiplier()  # Ball sofort anpassen

        # ========== EINGABE ==========
        keys = pygame.key.get_pressed()

        paddle_speed = BASE_PADDLE_SPEED * speed_multiplier

        # Linkes Paddle: W/S
        if keys[pygame.K_w]:
            paddle1.y -= paddle_speed
        if keys[pygame.K_s]:
            paddle1.y += paddle_speed

        # Rechtes Paddle: Pfeile
        if keys[pygame.K_UP]:
            paddle2.y -= paddle_speed
        if keys[pygame.K_DOWN]:
            paddle2.y += paddle_speed

        # Paddles im Fenster halten
        if paddle1.top < 0:
            paddle1.top = 0
        if paddle1.bottom > HEIGHT:
            paddle1.bottom = HEIGHT

        if paddle2.top < 0:
            paddle2.top = 0
        if paddle2.bottom > HEIGHT:
            paddle2.bottom = HEIGHT

        # ========== BALL BEWEGEN ==========
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Abprallen oben/unten
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Kollision mit Paddles
        if ball.colliderect(paddle1):
            ball_speed_x *= -1
            ball.left = paddle1.right
        if ball.colliderect(paddle2):
            ball_speed_x *= -1
            ball.right = paddle2.left

        # ========== PUNKTE ==========
        if ball.left <= 0:
            score_right += 1
            reset_ball()

        if ball.right >= WIDTH:
            score_left += 1
            reset_ball()

        # ========== GEWINN ==========
        if score_left >= WIN_SCORE:
            show_winner("Linker Spieler gewinnt!")
            score_left = 0
            score_right = 0
            reset_ball()

        if score_right >= WIN_SCORE:
            show_winner("Rechter Spieler gewinnt!")
            score_left = 0
            score_right = 0
            reset_ball()

        if keys[pygame.K_m]:
            show_winner("Rechter Spieler gewinnt")
            score_left = 0
            score_right = 0
            reset_ball()

        if keys[pygame.K_n]:
            show_winner("Linker Spieler gewinnt")
            score_left = 0
            score_right = 0
            reset_ball()   

        if keys[pygame.K_RIGHT]:
            score_right = 10
            score_left = 0

        if keys[pygame.K_LEFT]:
            score_left = 10
            score_right = 0    

        if keys[pygame.K_SPACE]:
            score_left = 0  

        # ========== ZEICHNEN ==========
        draw_window()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
