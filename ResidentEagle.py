import pygame

pygame.init() #to initiate the game
pygame.display.set_caption('Resident Eagle')
screen = pygame.display.set_mode((1320, 700))
clock = pygame.time.Clock()
running = True


class Player(pygame.sprite.Sprite):
    def __init__(self):
        ...
 
img = pygame.image.load('assets/black.png')
        

moving_down = False
moving_up = False
moving_left = False
moving_right = False

eagle = Player()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    screen.blit(img,(50,50))
    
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
            
        
            
            
            
    
        # flip() the display to put your work on screen
    pygame.display.update()
    clock.tick(60)
    
                
