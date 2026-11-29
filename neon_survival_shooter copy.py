import pygame
import random
import math


pygame.init()


# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Survival Shooter")


clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)


# Player
player_pos = [WIDTH//2, HEIGHT//2]
player_speed = 5
player_radius = 15


# Clones
clones = []
clone_time = 10


# Enemies
enemies = []
enemy_speed = 2
spawn_delay = 100
frame_count = 0


score = 0
running = True


def spawn_enemy():
    side = random.choice(["top","bottom","left","right"])
    if side == "top":
        return [random.randint(0, WIDTH), 0]
    elif side == "bottom":
        return [random.randint(0, WIDTH), HEIGHT]
    elif side == "left":
        return [0, random.randint(0, HEIGHT)]
    else:
        return [WIDTH, random.randint(0, HEIGHT)]

bomb_cooldown = 500
next_bomb_time = 0

explosion_x = None
explosion_y = None

while running:
    clock.tick(60)
    screen.fill((10, 10, 30))


    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            dx = mx - player_pos[0]
            dy = my - player_pos[1]
            dist = math.hypot(dx, dy)

            if frame_count >= next_bomb_time:
                if dist != 0:
                    dx, dy = dx/dist, dy/dist
                    clones.append({
                        "x": player_pos[0],
                        "y": player_pos[1],
                        "timer": 5  # 3 seconds at 60 FPS
                    })

                    next_bomb_time = frame_count + bomb_cooldown
                


    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        player_pos[1] += player_speed
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed


    # Keep inside screen
    player_pos[0] = max(0, min(WIDTH, player_pos[0]))
    player_pos[1] = max(0, min(HEIGHT, player_pos[1]))


    # Spawn enemies
    frame_count += 1
    if frame_count % spawn_delay == 0:
        enemies.append(spawn_enemy())


    # Move enemies
    for e in enemies:

        # Default target = player
        target_x = player_pos[0]
        target_y = player_pos[1]

        # Find nearest clone
        if clones:
            nearest_clone = min(
                clones,
                key=lambda c: math.hypot(c["x"] - e[0], c["y"] - e[1])
            )

            target_x = nearest_clone["x"]
            target_y = nearest_clone["y"]

        dx = target_x - e[0]
        dy = target_y - e[1]
        dist = math.hypot(dx, dy)

        if dist != 0:
            e[0] += dx / dist * enemy_speed
            e[1] += dy / dist * enemy_speed


    # Collision: clone vs enemy
    EXPLOSION_RADIUS = 100

    for e in enemies[:]:
        for c in clones[:]:
            if math.hypot(e[0] - c["x"], e[1] - c["y"]) < 15:

                explosion_x = c["x"]
                explosion_y = c["y"]

                enemies[:] = [
                    enemy for enemy in enemies
                    if math.hypot(
                        enemy[0] - explosion_x,
                        enemy[1] - explosion_y
                    ) > EXPLOSION_RADIUS
                ]

                clones.remove(c)
                score += 1
                break
    
    if explosion_x is not None:
        pygame.draw.circle(
            screen,
            (255, 200, 0),
            (int(explosion_x), int(explosion_y)),
            EXPLOSION_RADIUS,
            2
        )


    # Collision: enemy vs player
    for e in enemies:
        if math.hypot(e[0]-player_pos[0], e[1]-player_pos[1]) < 20:
            running = False
    
    cooldown_left = max(0, next_bomb_time - frame_count)

    cooldown_text = font.render(
        f"Bomb CD: {cooldown_left // 60:.0f}s",
        True,
        (255, 255, 255)
    )
    screen.blit(cooldown_text, (10, 50))


    # Increase difficulty
    if score % 1== 0 and score > 0:
        enemy_speed += 0.001
        spawn_delay = max(20, spawn_delay - 0.1)


    # Draw player
    pygame.draw.circle(screen, (0, 255, 200), player_pos, player_radius)


    # Draw clones
    for c in clones:
        pygame.draw.circle(screen, (255, 255, 100), (int(c["x"]), int(c["y"])), 5)


    # Draw enemies
    for e in enemies:
        pygame.draw.circle(screen, (255, 80, 80), (int(e[0]), int(e[1])), 12)


    # Score
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (10,10))


    pygame.display.update()


# Game Over screen
screen.fill((0,0,0))
text = font.render(f"Game Over! Score: {score}", True, (255,255,255))
screen.blit(text, (WIDTH//2 - 120, HEIGHT//2))
pygame.display.update()
pygame.time.delay(2000)


pygame.quit()