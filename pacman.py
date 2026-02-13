import pygame
import sys

pygame.init()

# =========================
# GRUNDKONFIGURATION
# =========================
WIDTH, HEIGHT = 1280, 720
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("School-PacMan – Design/World")

clock = pygame.time.Clock()

# =========================
# FARBEN & STYLES
# =========================
WHITE  = (255, 255, 255)
BLACK  = (0, 0, 0)
BLUE_1 = (20, 40, 120)
BLUE_2 = (40, 80, 180)
BLUE_3 = (80, 140, 255)
GREY   = (40, 40, 40)

# Für dynamisch wechselnden Hintergrund
DYNAMIC_COLORS = [BLACK, BLUE_1, BLUE_2, BLUE_3]
COLOR_CHANGE_TIME = 1.5  # Sekunden bis zum nächsten Farbwechsel


# =========================
# DATENSTRUKTUREN
# =========================
class PacStudent:
    """PacMan-Schüler mit Streberpullover (Design-Gruppe)"""
    def __init__(self, x, y, radius=25):
        self.x = x
        self.y = y
        self.radius = radius

        # Physik-Gruppe darf diese Werte verändern:
        self.vx = 0
        self.vy = 0

    def draw(self, surface):
        # Körper (weiß)
        pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), self.radius)

        # Mund (einfacher Keil; kann Physik-Gruppe später animieren)
        pygame.draw.polygon(surface, BLACK, [
            (self.x, self.y),
            (self.x + self.radius, self.y - self.radius // 2),
            (self.x + self.radius, self.y + self.radius // 2)
        ])

        # Streber-Pullover: Rechteck über dem unteren Teil + Streifen
        pullover_height = self.radius // 2
        pullover_rect = pygame.Rect(
            self.x - self.radius,
            self.y,
            self.radius * 2,
            pullover_height
        )
        pygame.draw.rect(surface, BLUE_3, pullover_rect)

        # Streifen auf dem Pullover
        stripe_y1 = self.y + pullover_height // 3
        stripe_y2 = self.y + 2 * pullover_height // 3
        pygame.draw.line(surface, WHITE,
                         (self.x - self.radius, stripe_y1),
                         (self.x + self.radius, stripe_y1), 2)
        pygame.draw.line(surface, WHITE,
                         (self.x - self.radius, stripe_y2),
                         (self.x + self.radius, stripe_y2), 2)


class TeacherGhost:
    """Lehrer-Geist (mit Krawatte & ggf. Brille)"""
    def __init__(self, x, y, color=BLUE_2):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 50
        self.color = color

        # Physik-Gruppe darf diese Werte verändern:
        self.vx = 0
        self.vy = 0

    def draw(self, surface):
        body_rect = pygame.Rect(
            self.x - self.width // 2,
            self.y - self.height // 2,
            self.width,
            self.height
        )

        # Grundkörper
        pygame.draw.rect(surface, self.color, body_rect, border_radius=10)

        # "Zacken" unten
        bottom_y = body_rect.bottom
        step = self.width // 4
        for i in range(5):
            x = body_rect.left + i * step
            tri_points = [
                (x, bottom_y),
                (x + step // 2, bottom_y + 8),
                (x + step, bottom_y)
            ]
            pygame.draw.polygon(surface, self.color, tri_points)

        # Augen
        eye_offset_x = 10
        eye_offset_y = -10
        eye_radius = 6
        pygame.draw.circle(
            surface, WHITE,
            (self.x - eye_offset_x, self.y + eye_offset_y),
            eye_radius
        )
        pygame.draw.circle(
            surface, WHITE,
            (self.x + eye_offset_x, self.y + eye_offset_y),
            eye_radius
        )
        pupil_radius = 3
        pygame.draw.circle(
            surface, BLACK,
            (self.x - eye_offset_x + 1, self.y + eye_offset_y + 1),
            pupil_radius
        )
        pygame.draw.circle(
            surface, BLACK,
            (self.x + eye_offset_x + 1, self.y + eye_offset_y + 1),
            pupil_radius
        )

        # Lehrer-Krawatte
        tie_top = (self.x, self.y + 2)
        tie_bottom = (self.x, body_rect.bottom + 10)
        pygame.draw.line(surface, BLACK, tie_top, tie_bottom, 3)

        # Optional: Brille
        glasses_width = 24
        glasses_rect = pygame.Rect(
            self.x - glasses_width // 2,
            self.y + eye_offset_y - eye_radius - 2,
            glasses_width,
            eye_radius * 2 + 4
        )
        pygame.draw.rect(surface, BLACK, glasses_rect, width=2)


class SchoolWorld:
    """Spielwelt: Schul-Labyrinth + dynamische Farben"""
    def __init__(self):
        self.time_since_color_change = 0.0
        self.current_color_index = 0

        # Beispiel-Labyrinth-Segmente (Design-Gruppe)
        self.walls = []
        self.create_maze()

    def create_maze(self):
        margin = 60
        thickness = 12

        # Außenrahmen
        self.walls.append(pygame.Rect(margin, margin, WIDTH - 2 * margin, thickness))
        self.walls.append(pygame.Rect(margin, HEIGHT - margin - thickness,
                                      WIDTH - 2 * margin, thickness))
        self.walls.append(pygame.Rect(margin, margin, thickness, HEIGHT - 2 * margin))
        self.walls.append(pygame.Rect(WIDTH - margin - thickness, margin,
                                      thickness, HEIGHT - 2 * margin))

        # "Klassenzimmer"-Blöcke im Inneren
        classroom_width = 180
        classroom_height = 100
        gap = 80

        # Obere Reihe
        self.walls.append(
            pygame.Rect(margin + gap, margin + 120, classroom_width, thickness)
        )
        self.walls.append(
            pygame.Rect(WIDTH - margin - gap - classroom_width, margin + 120,
                        classroom_width, thickness)
        )

        # Mittlere "Lehrerzimmer"-Zone
        self.walls.append(
            pygame.Rect(WIDTH // 2 - classroom_width // 2, HEIGHT // 2 - classroom_height // 2,
                        classroom_width, thickness)
        )

        # Untere Reihe
        self.walls.append(
            pygame.Rect(margin + gap, HEIGHT - margin - 120, classroom_width, thickness)
        )
        self.walls.append(
            pygame.Rect(WIDTH - margin - gap - classroom_width, HEIGHT - margin - 120,
                        classroom_width, thickness)
        )

    def update_background_color(self, dt):
        self.time_since_color_change += dt
        if self.time_since_color_change >= COLOR_CHANGE_TIME:
            self.time_since_color_change = 0
            self.current_color_index = (self.current_color_index + 1) % len(DYNAMIC_COLORS)

    def draw_background(self, surface):
        surface.fill(DYNAMIC_COLORS[self.current_color_index])

        # Dezente "Lichtkegel" wie Klassenraum-Beleuchtung
        for i in range(0, WIDTH, 200):
            pygame.draw.line(surface, GREY, (i, 0), (i + 80, HEIGHT), 1)

    def draw_maze(self, surface):
        for wall in self.walls:
            pygame.draw.rect(surface, BLUE_1, wall, border_radius=4)


# =========================
# SCHNITTSTELLE ZUR PHYSIK-GRUPPE
# =========================
def update_physics(pacman, ghosts, dt):
    """
    Physik:
    - PacMan-Bewegung mit Pfeiltasten
    - Grenzen des Bildschirms
    - (später) Kollisionen mit Wänden & Geistern
    """

    # --- Eingabe (Pfeiltasten) ---
    keys = pygame.key.get_pressed()
    dir_x = 0
    dir_y = 0

    if keys[pygame.K_LEFT]:
        dir_x = -1
    elif keys[pygame.K_RIGHT]:
        dir_x = 1

    if keys[pygame.K_UP]:
        dir_y = -1
    elif keys[pygame.K_DOWN]:
        dir_y = 1

    # Bewegungsgeschwindigkeit in Pixel pro Sekunde
    speed = 250

    # --- PacMan-Position updaten ---
    pacman.x += dir_x * speed * dt
    pacman.y += dir_y * speed * dt

    # --- Bildschirmgrenzen (einfacher "Kasten") ---
    r = pacman.radius
    if pacman.x - r < 0:
        pacman.x = r
    if pacman.x + r > WIDTH:
        pacman.x = WIDTH - r
    if pacman.y - r < 0:
        pacman.y = r
    if pacman.y + r > HEIGHT:
        pacman.y = HEIGHT - r

    # --- Geister-Verhalten (noch leer, kann später ergänzt werden) ---
    for g in ghosts:
        # Hier könnte später KI rein (z.B. zufällige Bewegung oder Verfolgung)
        pass


# =========================
# MAIN LOOP
# =========================
def main():
    world = SchoolWorld()

    # Startpositionen (kann Physik-Gruppe anpassen)
    pacman = PacStudent(WIDTH // 2, HEIGHT - 120)

    ghosts = [
        TeacherGhost(WIDTH // 3, HEIGHT // 3, color=BLUE_2),
        TeacherGhost(2 * WIDTH // 3, HEIGHT // 3, color=BLUE_3),
        TeacherGhost(WIDTH // 2, HEIGHT // 2, color=BLUE_1),
    ]

    running = True
    while running:
        dt_ms = clock.tick(FPS)
        dt = dt_ms / 1000.0  # Sekunden

        # ------------- EVENTS -------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # ------------- PHYSIK -------------
        update_physics(pacman, ghosts, dt)

        # ------------- WELT-UPDATE -------------
        world.update_background_color(dt)

        # ------------- ZEICHNEN -------------
        world.draw_background(screen)
        world.draw_maze(screen)

        pacman.draw(screen)
        for g in ghosts:
            g.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
