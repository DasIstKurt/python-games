

import pygame
import sys
import math

pygame.init()

# --- FENSTER-EINSTELLUNGEN ---
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pacman-Bewegung mit Pfeiltasten")

CLOCK = pygame.time.Clock()
FPS = 60

# --- FARBEN ---
BLACK  = (0, 0, 0)
YELLOW = (255, 255, 0)

# --- PACMAN-EINSTELLUNGEN ---
pacman_radius = 25
pacman_x = WIDTH // 2
pacman_y = HEIGHT // 2
pacman_speed = 5

# Richtung (dx, dy) – Start nach rechts
dir_x = 1
dir_y = 0


def draw_pacman(surface, x, y, radius, dir_x, dir_y):
    """
    Zeichnet einen einfachen "Pacman"-Kreis mit einem Mund,
    der in Bewegungsrichtung zeigt.
    """
    # Winkel für den Mund abhängig von der Richtung
    angle_open = math.radians(35)   # Mund-Öffnung
    if dir_x == 1 and dir_y == 0:      # rechts
        start_angle = angle_open
        end_angle   = 2 * math.pi - angle_open
    elif dir_x == -1 and dir_y == 0:   # links
        start_angle = math.pi + angle_open
        end_angle   = math.pi - angle_open
    elif dir_x == 0 and dir_y == -1:   # oben
        start_angle = -math.pi/2 + angle_open
        end_angle   = -math.pi/2 - angle_open + 2*math.pi
    elif dir_x == 0 and dir_y == 1:    # unten
        start_angle = math.pi/2 + angle_open
        end_angle   = math.pi/2 - angle_open + 2*math.pi
    else:
        # falls keine Richtung gesetzt ist: einfach Kreis
        start_angle = 0
        end_angle   = 2 * math.pi

    # Körper
    pygame.draw.circle(surface, YELLOW, (int(x), int(y)), radius)

    # Mund (Dreieck wird "schwarz über den Kreis" gezeichnet)
    mouth_points = [
        (x, y),
        (x + radius * math.cos(start_angle), y + radius * math.sin(start_angle)),
        (x + radius * math.cos(end_angle),   y + radius * math.sin(end_angle)),
    ]
    pygame.draw.polygon(surface, BLACK, mouth_points)


def main():
    global pacman_x, pacman_y, dir_x, dir_y

    running = True
    while running:
        CLOCK.tick(FPS)

        # --- EVENTS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # --- TASTENABFRAGE ---
        keys = pygame.key.get_pressed()

        # Richtung setzen (Pacman bewegt sich kontinuierlich)
        if keys[pygame.K_RIGHT]:
            dir_x, dir_y = 1, 0
        elif keys[pygame.K_LEFT]:
            dir_x, dir_y = -1, 0
        elif keys[pygame.K_UP]:
            dir_x, dir_y = 0, -1
        elif keys[pygame.K_DOWN]:
            dir_x, dir_y = 0, 1

        # --- POSITION AKTUALISIEREN ---
        pacman_x += dir_x * pacman_speed
        pacman_y += dir_y * pacman_speed

        # Bildschirmgrenzen (Pacman darf nicht rauslaufen)
        if pacman_x - pacman_radius < 0:
            pacman_x = pacman_radius
        if pacman_x + pacman_radius > WIDTH:
            pacman_x = WIDTH - pacman_radius
        if pacman_y - pacman_radius < 0:
            pacman_y = pacman_radius
        if pacman_y + pacman_radius > HEIGHT:
            pacman_y = HEIGHT - pacman_radius

        # --- ZEICHNEN ---
        WIN.fill(BLACK)
        draw_pacman(WIN, pacman_x, pacman_y, pacman_radius, dir_x, dir_y)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()


