import pygame

pygame.init()

WIDTH, HEIGHT = 700, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Crossy Road Obby")

running = True
clock = pygame.time.Clock()
PADDING = 10
BUTTON_W = 70
BUTTON_H = 60

player = pygame.Rect(350, 200, 50, 50)
player_vel_y = 0
GRAVITY = 0.6
JUMP_POWER = 15
PLAYER_SPEED = 5

camera_x = 0
camera_y = 0

floor = [
    ["X", ".", ".", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", "X", ".", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", "X", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", "X", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", "X", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "X", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "X", ".", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", "X", ".",".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "X","X", "X", "X", "X", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", "X", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".",".", ".", ".", ".", ".", "X", "X", ".", ".", "."],
    ["X", "X", "X", "X", "X", "X", "X", "X", "X", "X","X", "X", "X", "X", "X", "X", "X", "X", "X", "X"],
]

is_jumping = False

def draw_squares(camera_x, camera_y):
    blocks = []
    for row_idx, row in enumerate(floor):
        for col_idx, cell in enumerate(row):
            if cell == "X":
                x = PADDING + col_idx * (BUTTON_W + PADDING)
                y = PADDING + row_idx * (BUTTON_H + PADDING)
                
                screen_x = x - camera_x
                screen_y = y - camera_y
                
                if -BUTTON_W < screen_x < WIDTH and -BUTTON_H < screen_y < HEIGHT:
                    square = pygame.Rect(screen_x, screen_y, BUTTON_W, BUTTON_H)
                    pygame.draw.rect(screen, (0, 255, 0), square)
                    pygame.draw.rect(screen, (0, 0, 0), square, 2)
                
                world_square = pygame.Rect(x, y, BUTTON_W, BUTTON_H)
                blocks.append(world_square)
    
    return blocks

while running:
    screen.fill((135, 206, 235))

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_a]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player.x += PLAYER_SPEED
    
    player_vel_y += GRAVITY
    player.y += player_vel_y
    
    blocks = draw_squares(camera_x, camera_y)
    is_jumping = True
    for block in blocks:
        if (player.bottom >= block.top and 
            player.bottom <= block.bottom and 
            player_vel_y > 0 and
            player.right > block.left and 
            player.left < block.right):
            
            player.bottom = block.top
            player_vel_y = 0
            is_jumping = False
    
    if keys[pygame.K_SPACE] and not is_jumping:
        player_vel_y = -JUMP_POWER
        is_jumping = True
    
    if player.y > 800:
        player.x = 350
        player.y = 100
        player_vel_y = 0
    
    camera_x = player.x - WIDTH // 2 + player.width // 2
    camera_y = player.y - HEIGHT // 2 + player.height // 2
    
    world_width = 20 * (BUTTON_W + PADDING)
    world_height = 13 * (BUTTON_H + PADDING)
    camera_x = max(0, min(camera_x, world_width - WIDTH))
    camera_y = max(0, min(camera_y, world_height - HEIGHT))
    
    screen_player_x = player.x - camera_x
    screen_player_y = player.y - camera_y
    player_screen = pygame.Rect(screen_player_x, screen_player_y, player.width, player.height)
    pygame.draw.rect(screen, (255, 0, 0), player_screen)
    pygame.draw.rect(screen, (0, 0, 0), player_screen, 2)
    

    pygame.display.update()

pygame.quit()