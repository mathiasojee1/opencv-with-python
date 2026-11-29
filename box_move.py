import pygame
import pgzrun

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Move the Square")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

x = 250
y = 150
size = 50
speed = 2

running = True
while running:
    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE, (x, y, size, size))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and x > 0:
        x -= speed
    if keys[pygame.K_RIGHT] and x < WIDTH - size:
        x += speed
    if keys[pygame.K_UP] and y > 0:
        y -= speed
    if keys[pygame.K_DOWN] and y < HEIGHT - size:
        y += speed
    
    pygame.display.update()

pygame.quit()




