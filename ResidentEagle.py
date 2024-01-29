from typing import Any
import pygame
import random

#things for initialize the game
screen_width = 1300
screen_height = 700
pygame.init() #to initiate the game
pygame.display.set_caption('Resident Eagle')
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
running = True
background = pygame.image.load('assets/fondoOscuro.jpeg')
center = (screen_width/2,screen_height/2)


pygame.mouse.set_visible(False)


class Player(pygame.sprite.Sprite):
    def __init__(self,pos_x,pos_y):
        super().__init__()
        self.image = pygame.image.load('assets/black.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        
        self.x = pos_x
        self.y = pos_y
        
    def update(self):
        ...
        
        
moving_down = False
moving_up = False
moving_left = False
moving_right = False       
        
class Crosshair(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('assets/crosshair.png')
        self.rect = self.image.get_rect()
        self.gunshot = pygame.mixer.Sound('assets/gun-gunshot-02.wav')
        
    def shoot(self):
        self.gunshot.play()
        pygame.sprite.spritecollide(crosshair,zombie_group,True)
        
        
    def update(self):
        self.rect.center = pygame.mouse.get_pos()
  
  
  
class Zombie(pygame.sprite.Sprite):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__()
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        

eagle = Player(screen_width/2,screen_height/2)
player_group = pygame.sprite.Group()
player_group.add(eagle)


crosshair = Crosshair()
cross_group = pygame.sprite.Group()
cross_group.add(crosshair)

zombie_group = pygame.sprite.Group()
for i in range(6):
    zombie = Zombie('assets/zombie.png',random.randrange(0,screen_width),random.randrange(0,screen_height))
    zombie_group.add(zombie)
    

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
  
    screen.blit(background,(0,0))
    zombie_group.draw(screen)# blit posiciona la imagen del background dentro del espacio de screen.
    player_group.draw(screen) #dibuja el grupo de player.
    cross_group.draw(screen)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                moving_up = True  
            if event.key == pygame.K_a:
                moving_left = True
            if event.key == pygame.K_d:
                moving_right = False
            if event.key == pygame.K_s:
                moving_down = False   
            
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            crosshair.shoot()
                
                
    eagle.update()       
    cross_group.update() #SE ACTUALIZA EN CADA FRAME
    pygame.display.flip()        
    clock.tick(60)
    
                
