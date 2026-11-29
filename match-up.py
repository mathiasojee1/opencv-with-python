import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))
screen.fill((255, 255, 255))
pygame.display.update()

subway_surfer = pygame.image.load("images/subwaysurfer.png")
ludo = pygame.image.load("images/ludo.png")
templerun = pygame.image.load("images/templerun.png")
candycrush = pygame.image.load("images/candycrush.jpg")

screen.blit(candycrush, (150, 100))
screen.blit(templerun, (150, 200))
screen.blit(ludo, (150, 300))
screen.blit(subway_surfer, (150, 400))

font = pygame.font.SysFont("Times New Roman", 36)

text = font.render("Ludo", True, (0, 0, 0))
text1 = font.render("Subway Surfer", True, (0, 0, 0))
text2 = font.render("Temple Run", True, (0, 0, 0))
text3 = font.render("Candy Crush", True, (0, 0, 0))

screen.blit(text1, (350, 100))
screen.blit(text, (350, 200))
screen.blit(text2, (350, 300))
screen.blit(text3, (350, 400))
pygame.display.update()

def win_detect(pos):
    if 150 < pos[0] < 250 and 100 < pos[1] < 200:
        print("You clicked on candy crush")
        if 350 < pos[0] < 450 and 100 < pos[1] < 200:
            print("You clicked on candy crush")
    elif 150 < pos[0] < 250 and 200 < pos[1] < 300:
        print("You clicked on temple run")
        if 350 < pos[0] < 450 and 200 < pos[1] < 300:
            print("You clicked on temple run")
    elif 150 < pos[0] < 250 and 300 < pos[1] < 400:
        print("You clicked on ludo")
        if 350 < pos[0] < 450 and 300 < pos[1] < 400:
            print("You clicked on ludo")
    elif 150 < pos[0] < 250 and 400 < pos[1] < 500:
        print("You clicked on subway surfer")
        if 350 < pos[0] < 450 and 400 < pos[1] < 500:
            print("You clicked on subway surfer")

running = True

while running:

    event = pygame.event.poll()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if event.type == pygame.MOUSEBUTTONDOWN:
        pos = pygame.mouse.get_pos()
        pygame.draw.circle(screen, (0, 0, 0), pos, 20, 0)
        pygame.display.update()
    elif event.type == pygame.MOUSEBUTTONUP:
        pos2 = pygame.mouse.get_pos()
        pygame.draw.line(screen, (0, 0, 0), pos, pos2, 5)
        pygame.draw.circle(screen, (0, 0, 0), pos2, 20, 0)
        pygame.display.update()
    
        win_detect(pos)
        
pygame.quit()

