import pygame
import time

pygame.init()

WIDTH, HEIGHT = 600, 600

display_surface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Happy Birthday Animation")

image = pygame.image.load("images/backgroundone.jpg")
image = pygame.transform.scale(image, (WIDTH, HEIGHT))

while True:
    font = pygame.font.SysFont("Times New Roman", 72)
    text = font.render("Happy", True, (0, 0, 0))
    text2 = font.render("Birthday", True, (0, 0, 0))

    display_surface.fill((255, 255, 255))
    display_surface.blit(image, (0, 0))
    display_surface.blit(text, (210, 210))
    display_surface.blit(text2, (180, 264))
    pygame.display.update()
    time.sleep(2)

    image2 = pygame.image.load("images/backgroundtwo.jpg")
    font2 = pygame.font.SysFont("Arial", 36)
    text3 = font2.render("Wish you a bright future ahead!", True, (0, 0, 0))

    display_surface.fill((255, 255, 255))
    display_surface.blit(image2, (0, 0))
    display_surface.blit(text3, (30, 30))
    pygame.display.update()
    time.sleep(2)

    image3 = pygame.image.load("images/backgroundthree.jpg")
    display_surface.fill((255, 255, 255))
    display_surface.blit(image3, (0, 0))
    pygame.display.update()
    time.sleep(2)