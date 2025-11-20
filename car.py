import pygame, sys
from pygame.locals import *
import random, time
 
# Initialzing 
pygame.init()
 
# Setting up FPS 
FPS = 90
FramePerSec = pygame.time.Clock()
 
# Colors
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
 
# Main Variables
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
SCORE = 0
COINS = 0
 
# Fonts
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)
game_over = font.render("Game Over", True, BLACK)
 
background = pygame.image.load("AnimatedStreet.png")
 
# Screen
DISPLAYSURF = pygame.display.set_mode((400, 600))
DISPLAYSURF.fill(WHITE)
pygame.display.set_caption("Game")
 
# --- ENEMY ---
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)
 
    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if self.rect.top > 600:
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)
 

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
 
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0 and pressed_keys[K_LEFT]:
            self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH and pressed_keys[K_RIGHT]:
            self.rect.move_ip(5, 0)
 

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        
        self.weight = random.choice([1, 2, 3])

      
        size = 20 + self.weight * 10  # 30 / 40 / 50 px
        img = pygame.image.load("coin.png")
        self.image = pygame.transform.scale(img, (size, size))

        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), random.randint(0, 400))

    def move(self):
        self.rect.move_ip(0, 3)

        
        if self.rect.top > 600:
            self.weight = random.choice([1, 2, 3])
            size = 20 + self.weight * 10
            img = pygame.image.load("coin.png")
            self.image = pygame.transform.scale(img, (size, size))
            self.rect = self.image.get_rect(center=(random.randint(40, SCREEN_WIDTH - 40), 0))
 
# Sprites
P1 = Player()
E1 = Enemy()
C1 = Coin()
 
enemies = pygame.sprite.Group()
enemies.add(E1)

coins = pygame.sprite.Group()
coins.add(C1)

all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)
 

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 1000)
 

while True:
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            SPEED += 0.5
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
 
    DISPLAYSURF.blit(background, (0, 0))
 
    
    scores = font_small.render(f"Score: {SCORE}", True, BLACK)
    coins_text = font_small.render(f"Coins: {COINS}", True, BLACK)
    DISPLAYSURF.blit(scores, (10, 10))
    DISPLAYSURF.blit(coins_text, (300, 10))
 
    
    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        entity.move()
 
    
    if pygame.sprite.spritecollideany(P1, enemies):
        pygame.mixer.Sound('crash.wav').play()
        time.sleep(0.5)
        DISPLAYSURF.fill(RED)
        DISPLAYSURF.blit(game_over, (30, 250))
        pygame.display.update()
        for entity in all_sprites:
            entity.kill()
        time.sleep(2)
        pygame.quit()
        sys.exit()
 
    # Collision Player - Coin
    coin_collision = pygame.sprite.spritecollide(P1, coins, True)
    if coin_collision:
        picked = coin_collision[0]
        COINS += picked.weight

        
        new_coin = Coin()
        coins.add(new_coin)
        all_sprites.add(new_coin)

        
        if COINS % 10 == 0:
            SPEED += 2  # заметное ускорение
 
    pygame.display.update()
    FramePerSec.tick(FPS)
