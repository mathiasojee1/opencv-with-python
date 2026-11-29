import pygame
import random

pygame.init()

W, H = 800, 600

s = pygame.display.set_mode((W, H))
pygame.display.set_caption("Endless Highway")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)

player = pygame.Rect(W // 2 - 25, H - 100, 50, 90)
cars = []
lines = [i for i in range(-40, H, 80)]

RED = (220, 50, 50)
DARK_RED = (150, 0, 0)
YELLOW = (255, 220, 0)

score = 0
speed = 8
spawn = 0

running = True
game_over = False

def reset():
    global player, cars, lines, score, speed, spawn, game_over

    player = pygame.Rect(W // 2 - 25, H - 100, 50, 90)
    cars = []
    lines = [i for i in range(-40, H, 80)]

    score = 0
    speed = 5
    spawn = 0
    game_over = False
reset()



while running:
    clock.tick(60)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if game_over and e.type == pygame.KEYDOWN and e.key == pygame.K_r:
            reset()
    
    keys = pygame.key.get_pressed()

    if not game_over:

        if keys[pygame.K_LEFT]:
            player.x -= 7
        if keys[pygame.K_RIGHT]:
            player.x += 7
        spawn += 1
        
        player.x = max(170, min(W - 220, player.x))

        if spawn>30:
            lane = random.choice([220, 320, 420, 520])
            cars.append(pygame.Rect(lane, H*-0+ -100, 50, 90))
            spawn = 0
        for c in cars[:]:
            c.y += speed
            if c.y > H:
                cars.remove(c)
                score += 1
                if score % 10 == 0:
                    speed += 1
            if c.colliderect(player):
                game_over = True
        
    for i in range(len(lines)):
        lines[i] += speed
    lines = [-40 if y > H else y for y in lines]

    s.fill((40, 120, 40))
    pygame.draw.rect(s, (60, 60, 60), (150, 0, 500, H))
    pygame.draw.rect(s, (255, 255, 255), (145, 0, 5, H))
    pygame.draw.rect(s, (255, 255, 255), (650, 0, 5, H))

    for y in lines:
        pygame.draw.rect(s, (255, 255, 0), (397, y, 6, 40))
    pygame.draw.rect(s, (0, 180, 255), player, border_radius=8)

    for c in cars:
        pygame.draw.rect(s, DARK_RED, c, border_radius=8)
        pygame.draw.circle(s, YELLOW, (c.centerx - 10, c.bottom - 10), 5)
        pygame.draw.circle(s, YELLOW, (c.centerx + 10, c.bottom - 10), 5)
    
    pygame.draw.circle(s, YELLOW, (player.centerx - 10, player.top + 10), 5)
    pygame.draw.circle(s, YELLOW, (player.centerx + 10, player.top + 10), 5)
    
    s.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))

    if game_over:
        over = font.render("GAME OVER", True, RED)
        s.blit(over, (W//2 - over.get_width()//2, 220))

        final = font.render(f"Final Score: {int(score)}", True, (255, 255, 255))
        t2 = font.render("press R to restart", True, (255, 255, 255))
        
        s.blit(final, (W//2 - final.get_width()//2, 300))
        s.blit(t2, (W//2 - t2.get_width()//2, 340))
 
    pygame.display.flip()

pygame.quit()
    


