import pgzrun
import pygame

WIDTH = 300
HEIGHT = 450

BUTTON_W = 70
BUTTON_H = 60
PADDING = 10

BG = (30, 30, 30)
BTN = (60, 60, 60)
BTN_HOVER = (99, 99, 99)
TEXT_COLOR = "white"

display_value = ""

buttons = []

labels = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

def create_buttons():
    y = 100
    for row in labels:
        x = PADDING
        for label in row:
            rect = Rect((x, y), (BUTTON_W, BUTTON_H))
            buttons.append({"rect": rect, "label": label})
            x += BUTTON_W + PADDING
        y += BUTTON_H + PADDING

create_buttons()

def draw():
    screen.fill(BG)

    screen.draw.filled_rect(Rect(10, 20, 280, 60), (20, 20, 20))
    screen.draw.text(display_value, topleft=(20, 30), fontsize=40, color=TEXT_COLOR)
    
    for btn in buttons:
        rect = btn["rect"]
        
        color = BTN_HOVER if rect.collidepoint(pygame.mouse.get_pos()) else BTN
        screen.draw.filled_rect(rect, color)

        screen.draw.text(btn["label"], center=rect.center, fontsize=32, color=TEXT_COLOR)

def on_mouse_down(pos):
    global display_value
    for btn in buttons:
        if btn["rect"].collidepoint(pos):
            value = btn["label"]

            if value == "C":
                display_value = ""
            elif value == "=":
                try:
                    display_value = str(eval(display_value))
                except Exception:
                    display_value = "Error"
            else:
                display_value += value

pgzrun.go()