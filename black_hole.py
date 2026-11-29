import pygame
import math
import random

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Black Hole sandbox")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (5, 5, 15)
t = pygame.time.get_ticks()/500

PURPLE = (
    int(150+50*math.sin(t)),
    50,
    255
)
BLUE = (50, 150, 255)
RED = (255, 80, 80)

stars = []
for i in range(250):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 3)
    ])

hole = pygame.Vector2(WIDTH//2, HEIGHT//2)
gravity_power = 0.8
event_horizon = 25

class Particle:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.life = random.randint(20, 50)
        self.size = random.randint(1, 3)

    def update(self):
        self.life -= 1

    def draw(self):
        if self.life > 0:
            pygame.draw.circle(
                screen, PURPLE,
                self.pos,
                self.size
            )

particles = []

class Asteroid:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)

        angle = random.random()*math.pi*2
        speed = random.uniform(1, 4)

        self.vel = pygame.Vector2(math.cos(angle) * speed, math.sin(angle) * speed)

        self.trail=[]

        self.radius = random.randint(4, 10)

        self.color = random.choice([
            (random.randint(120, 220), random.randint(120, 220), random.randint(120, 220))
        ])

        self.dead = False

    def update(self):
        direction = hole - self.pos
        distance = direction.length()

        if distance > 1:
            force = gravity_power/(distance/50)
            self.vel += direction.normalize() * force

        self.pos += self.vel

        particles.append(Particle(self.pos.x, self.pos.y))

        if distance < event_horizon:
            self.dead = True

        if self.pos.x<0:
            self.pos.x = WIDTH
        if self.pos.x>WIDTH:
            self.pos.x = 0
        if self.pos.y<0:
            self.pos.y = HEIGHT
        if self.pos.y>HEIGHT:
            self.pos.y = 0

        self.trail.append(self.pos.copy())

        if len(self.trail)>18:
            self.trail.pop(0)

    def draw(self):
        pygame.draw.circle(screen,self.color,self.pos,self.radius)

        pygame.draw.circle(
            screen,
            (255,255,255),
            (
                self.pos.x-self.radius//3,
                self.pos.y-self.radius//3
            ),
            max(1,self.radius//4)
        )

        for i,p in enumerate(self.trail):
            pygame.draw.circle(
                screen,
                (100,100,255),
                p,
                max(1,i//5)
            )

asteroids = []

for i in range(50):
    asteroids.append(Asteroid(random.randint(0, WIDTH), random.randint(0, HEIGHT)))


nebula=[]

for i in range(80):

    nebula.append([
        random.randint(0,WIDTH),
        random.randint(0,HEIGHT),
        random.randint(50,180)
    ])

running = True

while running:
    clock.tick(60)

    gravity_power += 0.0001

    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            for i in range(5):
                asteroids.append(Asteroid(event.pos[0], event.pos[1]))

        if event.type == pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                gravity_power += 0.3

    mouse = pygame.Vector2(pygame.mouse.get_pos())
    hole += (mouse - hole) * 0.08

    for s in stars:
        brightness = random.randint(180,255)

        pygame.draw.circle(
            screen,
            (brightness//3, brightness//3, brightness),
            (s[0], s[1]),
            s[2]+2
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (s[0], s[1]),
            s[2]
        )

    for p in particles[:]:
        p.update()
        p.draw()

        if p.life <= 0:
            particles.remove(p)

    for a in asteroids[:]:
        a.update()
        a.draw()

        if a.dead:
            asteroids.remove(a)

    if random.random() < 0.03:
        side = random.randint(0, 3)

        if side == 0:
            asteroids.append(Asteroid(0, random.randint(0, HEIGHT)))
        elif side == 1:
            asteroids.append(Asteroid(WIDTH, random.randint(0, HEIGHT)))
        elif side == 2:
            asteroids.append(Asteroid(random.randint(0, WIDTH), 0))
        else:
            asteroids.append(Asteroid(random.randint(0, WIDTH), HEIGHT))

    for r in range(80,20,-6):

        alpha = 180-r

        glow = pygame.Surface((r*2,r*2),pygame.SRCALPHA)

        pygame.draw.circle(
            glow,
            (120,40,255,max(alpha,20)),
            (r,r),
            r
        )

        screen.blit(glow,(hole.x-r,hole.y-r))

    pygame.draw.circle(screen,(15,15,20),hole,34)
    pygame.draw.circle(screen,PURPLE,hole,28)
    pygame.draw.circle(screen,BLACK,hole,20)

    for n in nebula:

        surf=pygame.Surface((n[2]*2,n[2]*2),pygame.SRCALPHA)

        pygame.draw.circle(
            surf,
            (80,20,120,8),
            (n[2],n[2]),
            n[2]
        )

        screen.blit(
            surf,
            (n[0]-n[2],n[1]-n[2])
        )

    font = pygame.font.SysFont("Ariel", 24)

    panel = pygame.Surface((320,60),pygame.SRCALPHA)
    panel.fill((0,0,0,120))
    screen.blit(panel,(10,10))

    text = font.render(f"Asteroids: {len(asteroids)} Gravity: {gravity_power:.2f}", True, WHITE)

    screen.blit(text,(25,25))

    pygame.display.flip()

pygame.quit()






