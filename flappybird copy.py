import pygame
import random   
import sys

pygame.init()

WIDTH, HEIGHT = 500, 700
FPS = 60

WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

bird_x = 120
bird_y = HEIGHT // 2
bird_radius = 18
wing_timer = 0

gravity = 0.42
velocity = 0
jump_strength = -8.2

clouds = [
    [40, 80],
    [300, 120]
]

pipe_width = 80
pipe_gap = 180
pipe_cap_width = 100
pipe_cap_height = 20
pipe_speed = 4

pipes = []

def create_pipe():
    height = random.randint(100,450)
    return {
        "x": WIDTH,
        "top": height,
        "bottom": height + pipe_gap,
        "passed": False
    }

pipes.append(create_pipe())

score = 0
game_over = False

def reset_game():
    global bird_y, velocity, pipes, score, game_over

    bird_y = HEIGHT // 2
    velocity = 0
    pipes = [create_pipe()]
    score = 0
    game_over = False

running = True

while running:
    dt = clock.tick(FPS) / 16.67

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_SPACE:
                    velocity = jump_strength
            
            else:
                if event.key == pygame.K_r:
                    reset_game()
        
    if not game_over:
        
        velocity += gravity * dt
        bird_y += velocity * dt

        for cloud in clouds:
            cloud[0] -= 0.4 * dt

            if cloud[0] < -150:
                cloud[0] = WIDTH + 50
                cloud[1] = random.randint(40, 200)

        for pipe in pipes:
            pipe["x"] -= pipe_speed * dt
        
        if pipes[0]["x"] + pipe_width < 0:
            pipes.pop(0)
        
        if pipes[-1]["x"] < WIDTH - 220:
            pipes.append(create_pipe())
        
        for pipe in pipes:
            if not pipe["passed"] and pipe["x"] + pipe_width < bird_x:
                score += 1
                pipe["passed"] = True

        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            bird_y - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        wing_timer += 0.3

        angle = max(-35, min(velocity * 5, 90))

        if bird_y <= 0 or bird_y >= HEIGHT:
            game_over = True

        for pipe in pipes:
            top_rect = pygame.Rect(
                pipe["x"],
                0,
                pipe_width,
                pipe["top"]
            )
            bottom_rect = pygame.Rect(
                pipe["x"],
                pipe["bottom"],
                pipe_width,
                HEIGHT - pipe["bottom"]
            )

            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                game_over = True
        
    screen.fill((135, 206, 250))

    for x, y in clouds:
        pygame.draw.ellipse(screen, WHITE, (x, y, 90, 40))
        pygame.draw.ellipse(screen, WHITE, (x + 40, y - 10, 80, 50))

    pygame.draw.ellipse(screen, WHITE, (40, 80, 90, 40))
    pygame.draw.ellipse(screen, WHITE, (90, 70, 80, 50))
    pygame.draw.ellipse(screen, WHITE, (300, 120, 100, 45))
    pygame.draw.ellipse(screen, WHITE, (350, 110, 90, 55))

    for pipe in pipes:
        # Top pipe
        pygame.draw.rect(
            screen,
            (30, 170, 30),
            (pipe["x"], 0, pipe_width, pipe["top"])
        )

        pygame.draw.rect(
            screen,
            (60, 220, 60),
            (pipe["x"] + 5, 0, 10, pipe["top"])
        )

        # Bottom pipe
        pygame.draw.rect(
            screen,
            (30, 170, 30),
            (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"])
        )

        pygame.draw.rect(
            screen,
            (60, 220, 60),
            (pipe["x"] + 5, pipe["bottom"], 10, HEIGHT)
        )

        # Pipe caps
        pygame.draw.rect(
            screen,
            (40, 190, 40),
            (pipe["x"] - 10,
            pipe["top"] - pipe_cap_height,
            pipe_cap_width,
            pipe_cap_height),
            border_radius=4
        )

        pygame.draw.rect(
            screen,
            (40, 190, 40),
            (pipe["x"] - 10,
            pipe["bottom"],
            pipe_cap_width,
            pipe_cap_height),
            border_radius=4
)
    
    # Body
    bird_surface = pygame.Surface((60, 60), pygame.SRCALPHA)

    pygame.draw.circle(
        bird_surface,
        (255, 225, 40),
        (30, 30),
        bird_radius
    )

    wing_offset = abs(pygame.math.Vector2(0, 6).rotate(wing_timer * 25).y)

    pygame.draw.ellipse(
        bird_surface,
        (240, 200, 0),
        (22, 28 - wing_offset / 2, 16, 10 + wing_offset)
    )

    pygame.draw.circle(
        bird_surface,
        WHITE,
        (36, 24),
        5
    )

    pygame.draw.circle(
        bird_surface,
        BLACK,
        (37, 24),
        2
    )

    pygame.draw.polygon(
        bird_surface,
        (255, 140, 0),
        [
            (48, 30),
            (58, 27),
            (48, 34)
        ]
    )

    rotated = pygame.transform.rotate(bird_surface, -angle)
    rect = rotated.get_rect(center=(bird_x, bird_y))

    screen.blit(rotated, rect)

    score_text = big_font.render(str(score), True, WHITE)

    shadow = big_font.render(str(score), True, (60, 60, 60))

    screen.blit(shadow, (WIDTH//2 - score_text.get_width()//2 + 3, 23))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 20))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(170)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        text = big_font.render("GAME OVER", True, WHITE)
        screen.blit(
            text,
            (WIDTH//2 - text.get_width()//2, 220)
        )

        score_display = font.render(
            f"Final Score: {score}",
            True,
            WHITE
        )
        screen.blit(
            score_display,
            (WIDTH//2 - score_display.get_width()//2, 320)
        )

        restart = font.render(
            "Press R to Restart",
            True,
            WHITE
        )
        screen.blit(
            restart,
            (WIDTH//2 - restart.get_width()//2, 370)
        )

    pygame.display.flip()
