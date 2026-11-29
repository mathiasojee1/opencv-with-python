import pgzrun
from random import randint 

WIDTH = 600
HEIGHT = 500

score = 0
game_over = False

cat = Actor("cat")
cat.pos = 100, 100

mouse = Actor("mouse")
mouse.pos = 200, 200
mouse.dx = 2
mouse.dy = -2

def draw():
    screen.blit("background", (0, 0))
    mouse.draw()
    cat.draw()
    screen.draw.text("Score: "+ str(score), color="black", topleft=(10, 10))

    if game_over:
        screen.fill("pink")
        screen.draw.text(
            "Times up! Your final Score: "+ str(score),
            midtop=(WIDTH/2, 10),
            fontsize=40,
            color="red")

def place_mouse():
    mouse.x = randint(70, WIDTH - 70)
    mouse.y = randint(70, HEIGHT - 70)

def time_up():
    global game_over
    game_over = True

def update():
    global score

    if keyboard.a:
        cat.x = cat.x - 4
    if keyboard.d:
        cat.x = cat.x + 4
    if keyboard.w:
        cat.y = cat.y - 4
    if keyboard.s:
        cat.y = cat.y + 4

    mouse_collected = cat.colliderect(mouse)

    if mouse_collected:
        score = score + 10
        place_mouse()

clock.schedule(time_up, 60.0)
        
pgzrun.go()

while True:
    mouse.setx(mouse.xcor() + mouse.dx)
    mouse.sety(mouse.ycor() + mouse.dy)

    if mouse.xcor() > 290 or mouse.xcor() < -290:
      mouse.dx *= -1
    if mouse.ycor() > 190:
      mouse.dy *= -1
    if mouse.ycor() < -190:
      mouse.goto(0, 0)
      mouse.dy *= -1
    
    pgzrun.go()



