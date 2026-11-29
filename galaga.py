import pgzrun
import random

WIDTH, HEIGHT = 1200, 600

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
ship = Actor("galaga")
bug = Actor("bug")

ship.pos = (WIDTH // 2, HEIGHT - 60)

speed = 5

bullets = []

enemies = []

for x in range(8):
    for y in range(4):
        enemies.append(Actor("bug"))
        enemies[-1].x = 100 + 50 * x
        enemies[-1].y = 80 + 50 * y

score = 0
direction = 1
ship.dead = False
ship.countdown = 90

def display_score():
    screen.draw.text(str(score), (50, 30))

def gameOver():
    screen.draw.text("Game Over", (250, 300))

def on_key_down(key):
    if ship.dead == False:
        if key == keys.SPACE:
            bullets.append(Actor("bullet"))
            bullets[-1].x = ship.x
            bullets[-1].y = ship.y - 50

def update():
    global score, direction
    moveDown = False

    if ship.dead == False:
        if keyboard.left and ship.x > 40:
            ship.x -= speed
            if ship.x <= 0:
                ship.x = 0
    
        elif keyboard.right:
            ship.x += speed
            if ship.x >= WIDTH:
                ship.x = WIDTH
    
    if keyboard.space:
        print("pressing space")
        bullets.append(Actor("bullet"))
        bullets[-1].x = ship.x
        bullets[-1].y = ship.y
    
    for bullet in bullets:
        if bullet.y < 0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10
    
    if len(enemies) == 0:
        gameOver()
    
    if len(enemies) > 0 and (enemies[-1].x > WIDTH - 80 or enemies[0].x < 80):
        moveDown = True
        direction *= -1
    
    for enemy in enemies:
        enemy.x += 5*direction
        if moveDown== True:
            enemy.y += 100
        if enemy.y > HEIGHT:
            enemies.remove(enemy)
        
        for bullet in bullets:
            if enemy.colliderect(bullet):
                score += 100
                enemies.remove(enemy)
                bullets.remove(bullet)
                if len(enemies) == 0:
                    gameOver()
        
        if enemy.colliderect(ship):
            ship.dead = True
    
    if ship.dead:
        ship.countdown -= 1
    if ship.countdown == 0:
        ship.dead = False
        ship.countdown = 90

def draw():
    screen.clear()
    screen.fill(BLUE)

    for bullet in bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()
    if ship.dead == False:
        ship.draw()
    display_score()
    if len(enemies) == 0:
        gameOver()

pgzrun.go()

    







