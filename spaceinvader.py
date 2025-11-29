import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYERSTART_X = 370
PLAYERSTART_Y = 380
ENEMYSTART_Ymin = 50
ENEMYSTART_Ymax = 150
ENEMYSPEED_X = 1
ENEMYSPEED_Y = 2
BULLETSPEED_Y = 10
COLLISION_DISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader Game")

# Load all icons and images

icon = pygame.image.load('/Users/swagatmohanty/Documents/Python/Pygame/Space Invader/UFO.png')
pygame.display.set_icon(icon)
background = pygame.image.load('/Users/swagatmohanty/Documents/Python/Pygame/Space Invader/background.png')

# Initisalising the player variables

player_image = pygame.image.load('/Users/swagatmohanty/Documents/Python/Pygame/Space Invader/Player.png')
player_x = PLAYERSTART_X
player_y = PLAYERSTART_Y
player_x_change = 0

# Initisalising the enemy variables 

enemyImg = []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = []
n_of_enemy = 6

# Creating enemies 

for i in range(n_of_enemy):
    enemyImg.append(pygame.image.load('/Users/swagatmohanty/Documents/Python/Pygame/Space Invader/Enemy.png'))
    enemy_x.append(random.randint(0, SCREEN_WIDTH - 64))
    enemy_y.append(random.randint(ENEMYSTART_Ymin, ENEMYSTART_Ymax))
    enemy_x_change.append(ENEMYSPEED_X)
    enemy_y_change.append(ENEMYSPEED_Y)

# Creating Bullets Variable 

bulletImg = pygame.image.load('/Users/swagatmohanty/Documents/Python/Pygame/Space Invader/Bullet.png')
bullet_x = 0
bullet_y = PLAYERSTART_Y
bullet_x_change = 0
bullet_y_change = BULLETSPEED_Y
bullet_state = "ready"

# Creating score variables

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
text_x = 10
text_y = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)

# Writing Functions

def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_text():
    overtext = over_font.render("GAME OVER!", True, (255, 255, 255))
    screen.blit(overtext, (200, 250))

def player(x, y):
    screen.blit(player_image, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def collision(enemy_x, enemy_y, bullet_x, bullet_y):
    distance = math.sqrt((enemy_x - bullet_x)**2 + (enemy_y - bullet_y)**2)
    return distance < COLLISION_DISTANCE

# Game Loop

running = True

while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -5
            if event.key == pygame.K_RIGHT:
                player_x_change = 5
            if event.key == pygame.K_SPACE and bullet_state == 'ready':
                bullet_x = player_x
                fire_bullet(bullet_x, bullet_y)
        
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            player_x_change = 0

# Player Movement
      
    player_x += player_x_change
    player_x = max(0, min(player_x, SCREEN_WIDTH - 64))

# Enemy Movement
    
    for i in range(n_of_enemy):
        if enemy_y[i] > 340:
            for j in range(n_of_enemy):
                enemy_y[j] = 2000

            game_text()
            break
        
        enemy_x[i] += enemy_x_change[i]

        if enemy_x[i] <= 0 or enemy_x[i] >= SCREEN_WIDTH - 64:
            enemy_x_change[i] *= -1
            enemy_y[i] += enemy_y_change[i]

# Collision Check
        
        if collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y):
            bullet_y = PLAYERSTART_Y
            bullet_state = 'ready'
            score_value += 1
            enemy_x[i] = random.randint(0, SCREEN_WIDTH - 64)
            enemy_y[i] = random.randint(ENEMYSTART_Ymin, ENEMYSTART_Ymax)
        
        enemy(enemy_x[i], enemy_y[i], i)

# Bullet Movement
        
    if bullet_y <= 0:
        bullet_y = PLAYERSTART_Y
        bullet_state = 'ready'
    elif bullet_state == 'fire':
        fire_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_y_change

    player(player_x, player_y)
    show_score(text_x, text_y)
    pygame.display.update()