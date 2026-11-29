import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 700
TILE = 50

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Crossy Frog")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

GREEN = (50, 200, 50)
DARK_GREEN = (20, 120, 20)
GRAY = (60, 60, 60)
WHITE = (255,255,255)
BLACK = (0, 0, 0)

VISIBLE_ROWS = HEIGHT // TILE

rows = []

camera_y = 0
camera_speed = 0.4

boost_speed = 2.5
boost_timer = 0

frog_col = 6
frog_row = VISIBLE_ROWS - 2
frog_screen_y = HEIGHT - TILE * 2

def make_row():
    row = {
        "type": random.choice(["grass", "road"]),
        "cars": []
    }
    if row["type"] == "road":
        speed = random.choice([-3, -2, 2, 3])
        for i in range(3):
            row["cars"].append({
                "x": random.randint(0, WIDTH),
                "speed": speed,
                "color": random.choice([
                    (220,50,50),
                    (50,120,255),
                    (255,220,50),
                    (40,200,90),
                    (255,140,0),
                    (170,80,255),
                    (255,105,180)
                ])
            })
    return row

for i in range(40):
    if i >= VISIBLE_ROWS - 3:
        rows.append({"type": "grass","cars": []})
    else:
        rows.append(make_row())

running = True
game_over = False
score = 0

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            game_over = False
        
        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_LEFT:
                frog_col -= 1

            elif event.key == pygame.K_RIGHT:
                frog_col += 1

            elif event.key == pygame.K_UP:
                frog_row -= 1
                frog_screen_y -= TILE
                boost_timer = 60
                score += 1
            
            elif event.key == pygame.K_DOWN:
                frog_row += 1
                frog_screen_y += TILE

        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:
                rows.clear()

                for i in range(40):
                    if i >= VISIBLE_ROWS - 3:
                        rows.append({"type": "grass","cars": []})
                    else:
                        rows.append(make_row())

                frog_col = 6
                frog_row = VISIBLE_ROWS - 2

                camera_y = 0
                score = 0
                camera_speed = 0.4
                boost_speed = 2.5
                boost_timer = 0
                game_over = False

    frog_col = max(0,min(WIDTH // TILE - 1, frog_col))

    frog_screen_y = max(0,min(HEIGHT - TILE, frog_screen_y))

    if boost_timer > 0:
        current_speed = camera_speed + (boost_speed - camera_speed) * (boost_timer / 60)
        camera_y -= current_speed
        boost_timer -= 1

    else:
        camera_y -= camera_speed

    if score >= 10:
        camera_speed += 0.003
        boost_speed += 0.003

    if camera_y <= -TILE:
        camera_y = 0
        rows.pop()

        rows.insert(0, make_row())
        frog_row += 1

    for row in rows:
        if row["type"] != "road":
            continue

        for car in row["cars"]:
            car["x"] += car["speed"]
            if car["speed"] > 0 and car["x"] > WIDTH:
                car["x"] = -70

            elif car["speed"] < 0 and car["x"] < -70:
                car["x"] = WIDTH

    frog_x = frog_col * TILE
    frog_y = frog_row * TILE - camera_y

    if frog_y + 40 >= HEIGHT:
        game_over = True

    for i, row in enumerate(rows):
        if row["type"] != "road":
            continue

        row_y = i * TILE - camera_y

        frog_rect = pygame.Rect(
            frog_x,
            frog_y,
            40,
            40
        )

        for car in row["cars"]:
            car_rect = pygame.Rect(
                car["x"],
                row_y + 5,
                70,
                40
            )

            if frog_rect.colliderect(car_rect):
                game_over = True

    screen.fill(GREEN)

    for i in range(VISIBLE_ROWS + 1):
        if i >= len(rows):
            continue

        row = rows[i]
        row_type = row["type"]

        y = i * TILE - camera_y

        if row_type == "grass":
            color = GREEN
        else:
            color = GRAY

        pygame.draw.rect(screen,color,(0, y, WIDTH, TILE))

        if row_type == "road":
            for x in range(0, WIDTH, 60):
                pygame.draw.rect(screen,WHITE,(x, y + 22, 30, 5))

            for car in row["cars"]:
                pygame.draw.rect(
                    screen,
                    (car["color"]),
                    (car["x"], y + 10, 70, 25),
                    border_radius=6
                )

                pygame.draw.rect(
                    screen,
                    (car["color"]),
                    (car["x"] + 12, y + 2, 46, 18),
                    border_radius=5
                )

                pygame.draw.rect(
                    screen,
                    (180, 230, 255),
                    (car["x"] + 18, y + 5, 15, 10),
                    border_radius=2
                )

                pygame.draw.rect(
                    screen,
                    (180, 230, 255),
                    (car["x"] + 38, y + 5, 15, 10),
                    border_radius=2
                )

                pygame.draw.circle(screen, BLACK, (car["x"] + 15, y + 35), 5)
                pygame.draw.circle(screen, BLACK, (car["x"] + 55, y + 35), 5)

    pygame.draw.ellipse(screen,(40, 170, 40),(frog_x + 2, frog_y + 4, 36, 32))

    pygame.draw.circle(screen, WHITE, (frog_x + 12, frog_y + 8), 5)
    pygame.draw.circle(screen, WHITE, (frog_x + 28, frog_y + 8), 5)

    pygame.draw.circle(screen, BLACK, (frog_x + 12, frog_y + 8), 2)
    pygame.draw.circle(screen, BLACK, (frog_x + 28, frog_y + 8), 2)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(170)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        title = big_font.render("GAME OVER", True, WHITE)
        screen.blit(title,(WIDTH // 2 - title.get_width() // 2, 220))

        score_text = font.render(f"Final Score: {score}",True,WHITE)
        screen.blit(score_text,(WIDTH // 2 - score_text.get_width() // 2, 320))

        restart = font.render("Press R to Restart",True,WHITE)
        screen.blit(restart,(WIDTH // 2 - restart.get_width() // 2, 380))

    pygame.display.flip()

pygame.quit()