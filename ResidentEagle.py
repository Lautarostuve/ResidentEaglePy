from typing import Any
import pygame
import random
import Menu
import levels
import math
# FUNCIONES BASICAS DE PYGAME
#things for initialize the game
screen_width = 1400
screen_height = 700
pygame.init() #to initiate the game
pygame.display.set_caption('Resident Eagle')
screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
clock = pygame.time.Clock()
running = True
pygame.mouse.set_visible(False)

fullscreen = False

#Para scrolear el fondo
scroll_thresh = 1200
rows = 10
cols = 150
screen_scroll = [0,0]
bg_scroll = 0

#BACKGROUND 
background_prueba1 = pygame.image.load('assets/cuadricula.jpg')
background_prueba = pygame.transform.scale(background_prueba1,(screen_width,screen_height))

background1 = pygame.image.load('assets/marmol_background.jpg')
background = pygame.transform.scale(background1,(screen_width,screen_height))

background2 = pygame.image.load('assets/backgroundInferno1.jpg')
background_inferno = pygame.transform.scale(background2,(screen_width,screen_height))

backgroundPortal1 = pygame.image.load('assets/enteringThePortal1.jpg')
backgroundPortal1 = pygame.transform.scale(backgroundPortal1,(screen_width,screen_height))

backgroundPortal2 = pygame.image.load('assets/enteringThePortal2.jpg')
backgroundPortal2 = pygame.transform.scale(backgroundPortal2,(screen_width,screen_height))


center = (screen_width/2,screen_height/2)

bossScreamer1 = pygame.image.load('assets/fondoDiablo1.jpg')
bossScreamer = pygame.transform.scale(bossScreamer1,(screen_width,screen_height))
boss_sound = pygame.mixer.Sound('assets/boss_sound.mp3')

#TEXT
text_font = pygame.font.SysFont('modernno20',30)
def draw_text(text,font,col,x,y):
    img = font.render(text,True,col)
    screen.blit(img,(x,y))

#Game variables
level = 0
bossCounter = 0
enemies_to_kill = 0
puerta_no_creada = True
tiempo_cambio_nivel = 0
boss_sound_counter = 0

# CLASES
class Player(pygame.sprite.Sprite):
    def __init__(self,pos_x,pos_y):
        super().__init__()
        self.image = pygame.image.load('assets/black.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        self.lucky = 70
        
        self.count = 0
        self.momento_del_ataque = 0
        #Cuidado porque puede estar en inmortal
        self.lifes = 100
        self.kills = 0
        
        self.downPressed = False
        self.upPressed = False
        self.leftPressed = False
        self.rightPressed = False
        
        self.unlock_gunshot = False
        
        self.last ='r'
        
        self.hurt_sound =pygame.mixer.Sound('assets/eagle_hurt.mp3')
        
        self.gun = 'Shuriken'
        
        self.bossKills = 0
       
    def update(self):
        self.rect.center = (self.x,self.y)
        if self.downPressed:
            self.moveDown()
        if self.upPressed:
            self.moveUp()
        if self.rightPressed:
            self.moveRight()
        if self.leftPressed:
            self.moveLeft()
            
        if pygame.time.get_ticks() - self.momento_del_ataque < 500:
            if self.last == 'r':
                self.image = pygame.image.load('assets/blackHurted.png')
            elif self.last == 'l':
                self.image = pygame.image.load('assets/blackHurtedL.png')
            
    def moveUp(self):
        if self.y > 50: 
            self.y -= self.velocity
            
    
    def moveDown(self):
        if self.y < screen_height - 100:
            self.y += self.velocity
            
    def moveLeft(self):
        if self.x > 50:
            self.x -= self.velocity
            self.image = pygame.image.load('assets/blackLeft.png')
            self.last = 'l'
            
        
    def moveRight(self):
        if self.x < screen_width - 100:
            self.x += self.velocity
            self.image = pygame.image.load('assets/black.png')
            self.last = 'r'
           
  
    def zombieAttack(self):
        cooldown = 2000     #Cuando un zombie te golpea, tenes 2 segundos sin que nada te haga danio
        self.count += 1
        
        if  pygame.time.get_ticks() - self.momento_del_ataque > cooldown or self.count == 1:
            self.lifes -= 1
            self.hurt_sound.play()
            if self.lifes == 0:
                self.kill()
            self.momento_del_ataque = pygame.time.get_ticks()
            
            
    def heal(self):
        self.lifes += 1
        
    def speed(self):
        self.velocity += 1
    
    def get_lucky(self):
        if self.lucky > 5:
            self.lucky -= 5

        
        
class Crosshair(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('assets/crosshair.png')
        self.rect = self.image.get_rect()
        
        
    def shoot(self):
        #Para que aparezca el shuriken
        if eagle.gun == 'Shuriken':
            shuriken = Shuriken(eagle.x,eagle.y,pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1])
            shuriken_group.add(shuriken)
            shuriken.sound.play()
            
        
        if eagle.gun == 'Gun':
            gun = Gun(eagle.x,eagle.y,pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1])
            shuriken_group.add(gun)
            gun.sound.play()
            gun = Gun(eagle.x + 30,eagle.y +30,pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1])
            shuriken_group.add(gun)
            
            
        
    def update(self):
        self.rect.center = pygame.mouse.get_pos()
 
            
class Shuriken(pygame.sprite.Sprite):

    def __init__(self,pos_x,pos_y,pos_to_move_x,pos_to_move_y):
        super().__init__()
        self.image = pygame.image.load('assets/shuriken.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        self.velocity = 20
        self.position_to_move_x = pos_to_move_x
        self.position_to_move_y = pos_to_move_y
        self.count = 0
        self.x = pos_x
        self.y = pos_y
        
        self.distance = 70
        self.sound = pygame.mixer.Sound('assets/shuriken.mp3')
        

        angle = math.atan2(pos_to_move_y - pos_y, pos_to_move_x - pos_x)
        self.dx = math.cos(angle)*self.velocity
        self.dy = math.sin(angle)*self.velocity

    
    def update(self):
        self.count += 1
        
        self.x += int(self.dx)
        self.y += int(self.dy)
        
        self.rect.center = (self.x,self.y)
        
        self.attack()
        
        if pygame.sprite.spritecollide(self,enemies_group,False):
            self.kill()
        #Desaparece cuando llega cerca de la posicion objetivo  
        elif self.count == self.distance:
            self.kill()
        
            
    def attack(self):
        for enemie in enemies_group:
            if pygame.sprite.collide_rect(self,enemie):
                enemie.shooted()
    
        for fire in fire_group:
            if pygame.sprite.collide_rect(self,fire):
                    fire.shooted(pygame.time.get_ticks())


class Gun(Shuriken):

    def __init__(self,pos_x,pos_y,pos_to_move_x,pos_to_move_y):
        super().__init__(pos_x,pos_y,pos_to_move_x,pos_to_move_y)
        self.image = pygame.image.load('assets/bala.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        self.velocity = 15
        self.position_to_move_x = pos_to_move_x
        self.position_to_move_y = pos_to_move_y
        self.count = 0
        self.x = pos_x
        self.y = pos_y
        self.distance = 45
        
        self.sound = pygame.mixer.Sound('assets/gunshot.wav')

        angle = math.atan2(pos_to_move_y - pos_y, pos_to_move_x - pos_x)
        print(angle)
        self.dx = math.cos(angle)*self.velocity
        self.dy = math.sin(angle)*self.velocity
        
        
class FireBall(pygame.sprite.Sprite):
    def __init__(self,pos_x,pos_y,pos_to_move):
        super().__init__()
        self.image = pygame.image.load('assets/fuego.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        self.x = pos_x
        self.y = pos_y
        self.velocity = 20
        self.position_to_move = pos_to_move
        
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/fuego.png'))
        self.sprites.append(pygame.image.load('assets/fuego1.png'))
        self.sprites.append(pygame.image.load('assets/fuego2.png'))
        self.sprites.append(pygame.image.load('assets/fuego3.png'))
        
        self.current = 0
        self.animation = 0 
        self.image = self.sprites[self.current]
        
        self.lifes = 3
    
        self.count = 0
        
        self.timeOfrespawn = pygame.time.get_ticks()
        
    def update(self):
        self.count += 1
        
        if self.position_to_move == 'up':
            self.y -= self.velocity
        
        elif self.position_to_move == 'down':
            self.y += self.velocity
            
        elif self.position_to_move == 'left':
            self.x -= self.velocity
            
        elif self.position_to_move == 'right':
            self.x += self.velocity
            
        elif self.position_to_move == 'ul':
            self.y -= self.velocity / 2.2
            self.x -= self.velocity / 2.2
                        
        elif self.position_to_move == 'ur':
            self.y -= self.velocity / 2.2
            self.x += self.velocity / 2.2
        
        elif self.position_to_move == 'dl':
            self.y += self.velocity / 2.2
            self.x -= self.velocity / 2.2
        
        elif self.position_to_move == 'dr':
            self.y += self.velocity / 2.2
            self.x += self.velocity / 2.2

        self.rect.center = (self.x,self.y)
    
        if pygame.sprite.spritecollide(self,player_group,False):
            for player in player_group:
                player.zombieAttack()
            self.kill()
        
        elif self.count == 2000:
            self.kill()
            
        #to change the animation
        self.current += 0.2   
        if self.current >= len(self.sprites):
            self.current = 0
        else: 
            self.image = self.sprites[int(self.current)] 
    
    def shooted(self,ticks):
        if ticks - self.timeOfrespawn > 200:
            self.lifes -= 1
        if self.lifes == 0:
            self.kill()
        
        
class InteligentBullet(pygame.sprite.Sprite):
    def __init__(self,pos_x,pos_y,speed):
        super().__init__()
        self.image = pygame.image.load('assets/fuego.png')
        self.rect = self.image.get_rect(center = (pos_x,pos_y))
        self.x = pos_x
        self.y = pos_y
        self.velocity = speed
    
        self.current = 0
        self.animation = 0 

        self.distance = 80
        self.lifes = 2
    
        self.count = 0
        
        self.timeOfrespawn = pygame.time.get_ticks()
        
        angle = math.atan2(eagle.y - pos_y, eagle.x - pos_x)
        self.dx = math.cos(angle)*self.velocity
        self.dy = math.sin(angle)*self.velocity
        
    def update(self):
        self.count += 1
        
        self.x += int(self.dx)
        self.y += int(self.dy)
        
        self.rect.center = (self.x,self.y)
        
        self.attack()
        
        if pygame.sprite.spritecollide(self,player_group,False):
            self.kill()
        #Desaparece cuando llega cerca de la posicion objetivo  
        elif self.count == self.distance:
            self.kill()
            
    def attack(self):
        if pygame.sprite.collide_rect(self,eagle):
            eagle.zombieAttack()
    
    def shooted(self,time):
        self.lifes -= 1
        if self.lifes == 0:
            self.kill()
            
# ENEMIES     
class Zombie(pygame.sprite.Sprite):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__()
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        
        self.lifes = 5
        self.count = 0
        
    def shooted(self):
        self.lifes -= 1
        self.die()
        if self.lifes == 4:
            self.image = pygame.image.load('assets/zombie4.png')
        elif self.lifes == 3:
            self.image = pygame.image.load('assets/zombie3.png')
        elif self.lifes == 2:
            self.image = pygame.image.load('assets/zombie2.png')
        elif self.lifes == 1:
            self.image = pygame.image.load('assets/zombie1.png')
    
            
    def die(self):
        if self.lifes <= 0:
            luck = eagle.lucky
            n = random.randrange(0,luck)
            m = random.randrange(0,luck)
            o = random.randrange(0,luck)
            p = random.randrange(0,luck * 2)
            if n == 1:
                corazon = Corazon(self.x,self.y) #Cuando muere hay una posibilidad de que aparezca un corazon
                corazon_group.add(corazon)
            if m == 1:
                agua = Agua(self.x,self.y)
                corazon_group.add(agua)
            if o == 1:
                potion = Potion(self.x,self.y)
                corazon_group.add(potion)
            if p == 1:
                gunshot = Gunshot_in_floor(self.x,self.y)
                corazon_group.add(gunshot)
            self.kill()
            eagle.kills += 1
           
           
    def update(self):
        if eagle.x > self.x:
            self.x += self.velocity
        else:
            self.x -= self.velocity
        if eagle.y > self.y:
            self.y += self.velocity
        else:
            self.y -= self.velocity
        
        self.rect.center = (self.x,self.y)
        
        if pygame.sprite.collide_rect(self,eagle):
            eagle.zombieAttack()
            
            
            
class Aguila(Zombie):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__(picture_path,pos_x,pos_y)
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        
        self.lifes = 3
        self.count = 0
        
    def shooted(self):
        self.lifes -= 1
        self.die()
        

class Boss(Zombie):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__(picture_path,pos_x,pos_y)
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        
        self.lifes = 100
        self.count = 0
        
    def shooted(self):
        self.lifes -= 1
        if self.lifes == 50:
            self.image = pygame.image.load('assets/diabloJefe.png')
        self.die()
        if self.lifes == 0:
            eagle.bossKills +=1
        
    def shoot(self):
        fire1 = FireBall(self.x,self.y,'up')
        fire_group.add(fire1)
        fire2 = FireBall(self.x,self.y,'left')
        fire_group.add(fire2)
        fire3 = FireBall(self.x,self.y,'down')
        fire_group.add(fire3)
        fire4 = FireBall(self.x,self.y,'right')
        fire_group.add(fire4)
        fire5 = FireBall(self.x,self.y,'ul')
        fire_group.add(fire5)
        fire6 = FireBall(self.x,self.y,'ur')
        fire_group.add(fire6)
        fire7 = FireBall(self.x,self.y,'dl')
        fire_group.add(fire7)
        fire8 = FireBall(self.x,self.y,'dr')
        fire_group.add(fire8)
        
        for fire in fire_group:
            bullet_group.add(fire)
    
class Prisionero(Zombie):        
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__(picture_path,pos_x,pos_y)
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        
        self.lifes = 3
        self.count = 0
        
    def shooted(self):
        self.lifes -= 1
        self.die()
        if self.lifes == 2:
            self.image = pygame.image.load('assets/prisionero2.png')
            self.faster(2)
        elif self.lifes == 1:
            self.image = pygame.image.load('assets/prisionero3.png')
            self.faster(4)
        
    def faster(self,speed):
        self.velocity += speed
        
        
class Dragon(Zombie):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__(picture_path,pos_x,pos_y)
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 3
        
        self.lifes = 10
        self.count = 0
        
        self.shoot_counting = 0
        
        
    def shooted(self):
        self.lifes -= 1
        self.die()
        
        
    def shoot(self):
        self.shoot_counting += 1
        if self.shoot_counting < 8:
            fire = InteligentBullet(self.x,self.y,5)
            fire_group.add(fire)           

class Fire_zombie(Zombie):
    def __init__(self,picture_path,pos_x,pos_y):
        super().__init__(picture_path,pos_x,pos_y)
        self.image = pygame.image.load(picture_path)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        
        self.x = pos_x
        self.y = pos_y
        self.velocity = 5
        
        self.lifes = 5
        self.count = 0
        
        self.shoot_counting = 0
        
    def shooted(self):
        self.lifes -= 1
        self.die()
        
    def shoot(self):
        self.shoot_counting += 1
        if self.shoot_counting < 2:
            fire = InteligentBullet(self.x,self.y,8)
            fire_group.add(fire) 
        
class Corazon(pygame.sprite.Sprite):
    def __init__(self,pos_x,pos_y):
        super().__init__()
        self.image = pygame.image.load('assets/corazon.png')
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        self.x = pos_x
        self.y = pos_y
        self.sound = pygame.mixer.Sound('assets/corazon.mp3')
    
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/corazon.png'))
        self.sprites.append(pygame.image.load('assets/corazon1.png'))
        self.sprites.append(pygame.image.load('assets/corazon2.png'))
        self.sprites.append(pygame.image.load('assets/corazon3.png'))
        self.sprites.append(pygame.image.load('assets/corazon4.png'))
        self.sprites.append(pygame.image.load('assets/corazon5.png'))
        self.sprites.append(pygame.image.load('assets/corazon6.png'))
        self.sprites.append(pygame.image.load('assets/corazon7.png'))
        self.sprites.append(pygame.image.load('assets/corazon8.png'))
        self.sprites.append(pygame.image.load('assets/corazon9.png'))
        self.sprites.append(pygame.image.load('assets/corazon10.png'))

        self.current = 0
        self.animation = 0 
        self.image = self.sprites[self.current]
        
        
    def animate(self):
        pygame.sprite.collide_rect(self,eagle)  
            
    def action(self):
        self.sound.play()
        eagle.heal()
    
    def update(self):
        if pygame.sprite.collide_rect(self,eagle):
            self.animation = 1
        
        if self.animation == 1:
            self.current += 0.5
                
            if self.current >= len(self.sprites):
                self.action()
                self.animation = 0
                self.kill()
            else: 
                self.image = self.sprites[int(self.current)]       
            
class Agua(Corazon):
    def __init__(self,pos_x,pos_y):
        super().__init__(pos_x,pos_y)
        self.image = pygame.image.load('assets/agua.png')
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        self.x = pos_x
        self.y = pos_y
        self.sound = pygame.mixer.Sound('assets/agua.mp3')
        
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/agua.png'))
        self.sprites.append(pygame.image.load('assets/agua1.png'))
        self.sprites.append(pygame.image.load('assets/agua2.png'))
        self.sprites.append(pygame.image.load('assets/agua3.png'))
        self.sprites.append(pygame.image.load('assets/agua4.png'))
        self.sprites.append(pygame.image.load('assets/agua5.png'))
        self.sprites.append(pygame.image.load('assets/agua6.png'))
        self.sprites.append(pygame.image.load('assets/agua7.png'))
        self.sprites.append(pygame.image.load('assets/agua8.png'))
        self.sprites.append(pygame.image.load('assets/agua9.png'))
        self.sprites.append(pygame.image.load('assets/agua10.png'))
        
        

        self.current = 0
        self.animation = 0 
        self.image = self.sprites[self.current]
        
    def action(self):
        self.sound.play()
        eagle.speed()

class Potion(Agua):
    def __init__(self,pos_x,pos_y):
        super().__init__(pos_x,pos_y)
        self.image = pygame.image.load('assets/potion.png')
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        self.x = pos_x
        self.y = pos_y
        self.sound = pygame.mixer.Sound('assets/potion.mp3')
        
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/potion.png'))
        self.sprites.append(pygame.image.load('assets/potion1.png'))
        self.sprites.append(pygame.image.load('assets/potion2.png'))
        self.sprites.append(pygame.image.load('assets/potion3.png'))
        self.sprites.append(pygame.image.load('assets/potion4.png'))
        self.sprites.append(pygame.image.load('assets/potion5.png'))
        self.sprites.append(pygame.image.load('assets/potion6.png'))
        self.sprites.append(pygame.image.load('assets/potion7.png'))
        self.sprites.append(pygame.image.load('assets/potion8.png'))
        self.sprites.append(pygame.image.load('assets/potion9.png'))
        self.sprites.append(pygame.image.load('assets/potion10.png'))

        self.current = 0
        self.animation = 0 
        self.image = self.sprites[self.current]
    
    def action(self):
        self.sound.play()
        eagle.get_lucky()

class Gunshot_in_floor(Agua):
    def __init__(self,pos_x,pos_y):
        super().__init__(pos_x,pos_y)
        self.image = pygame.image.load('assets/corazon.png')
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x,pos_y]
        self.x = pos_x
        self.y = pos_y
        self.sound = pygame.mixer.Sound('assets/gunshot_reload.mp3')
    
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/gunshot.png'))
        

        self.current = 0
        self.animation = 0 
        self.image = self.sprites[self.current]
        
    def action(self):
        self.sound.play()
        eagle.gun = 'Gun'
        eagle.unlock_gunshot = True
        inventory.current = 1
    
    

class Puerta(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('assets/puerta1.png')
        self.rect = self.image.get_rect()
        self.rect.center = [screen_width / 2 - 5,screen_height / 2 - 280]
        self.x = screen_width / 2
        self.y = screen_height / 2
        
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/puerta1.png'))
        self.sprites.append(pygame.image.load('assets/puerta2.png'))
        self.sprites.append(pygame.image.load('assets/puerta3.png'))
        self.sprites.append(pygame.image.load('assets/puerta4.png'))
        self.sprites.append(pygame.image.load('assets/puerta5.png'))
        self.sprites.append(pygame.image.load('assets/puerta6.png'))
        self.sprites.append(pygame.image.load('assets/puerta7.png'))
        self.sprites.append(pygame.image.load('assets/puerta8.png'))
    

        self.current = 0 
        self.image = self.sprites[self.current]
        
    def update(self):
        if pygame.sprite.collide_rect(self,eagle):
            global level
            level += 1
            self.kill()
            global tiempo_cambio_nivel
            tiempo_cambio_nivel = pygame.time.get_ticks()
        self.current += 0.15
                
        if self.current >= len(self.sprites):
            self.current = 0
        else: 
            self.image = self.sprites[int(self.current)]   


class Inventory(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image =pygame.image.load('assets/inventory1.png')
        self.rect = self.image.get_rect()
        self.rect.center = [200 , screen_height - 100]
        
        self.sprites = []
        self.sprites.append(pygame.image.load('assets/inventory1.png'))
        self.sprites.append(pygame.image.load('assets/inventory3.png'))
        self.sprites.append(pygame.image.load('assets/inventory4.png'))
    

        self.current = 0 
        self.image = self.sprites[self.current]
        
    def update(self):
        self.rect.left = 30
        self.rect.bottom = screen_height - 30
                
        self.image = self.sprites[int(self.current)]
            
    def update1(self):
        if eagle.unlock_gunshot:
            self.current = 2
            eagle.gun = 'Shuriken'
        else:
            self.current = 0  
    
    def update2(self):
        if eagle.unlock_gunshot:
            self.current = 1
            eagle.gun = 'Gun'
        else:
            self.current = 0
    
    
    

#      EVENTOS 
ZOMBIEMOVEMENT = pygame.USEREVENT + 1 #creo el evento para el movimiento del zombie
pygame.time.set_timer(ZOMBIEMOVEMENT,100)

ZOMBIERESPAWN = pygame.USEREVENT + 2 #creo el evento para el movimiento del zombie
pygame.time.set_timer(ZOMBIERESPAWN,1700)

AGUILAMOVEMENT = pygame.USEREVENT + 3
pygame.time.set_timer(AGUILAMOVEMENT,50) 

BOSSMOVEMENT = pygame.USEREVENT + 4
pygame.time.set_timer(BOSSMOVEMENT,100) 

FIRESPAWN = pygame.USEREVENT + 5
pygame.time.set_timer(FIRESPAWN,1800)

FIREBALLMOVEMENT = pygame.USEREVENT + 6
pygame.time.set_timer(FIREBALLMOVEMENT,60)
 
DRAGONSHOOTING = pygame.USEREVENT + 7
pygame.time.set_timer(DRAGONSHOOTING,100)

DRAGONSTARTSHOOTING = pygame.USEREVENT + 8
pygame.time.set_timer(DRAGONSTARTSHOOTING,3000)

# INSTANCIAR PERSONAJES

crosshair = Crosshair()
cross_group = pygame.sprite.Group()
cross_group.add(crosshair)

shuriken_group = pygame.sprite.Group()
fire_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()

zombie_group = pygame.sprite.Group()
aguila_group = pygame.sprite.Group()
boss_group = pygame.sprite.Group()
prisionero_group = pygame.sprite.Group()
dragon_group = pygame.sprite.Group()
fire_zombie_group = pygame.sprite.Group()

enemies_group = pygame.sprite.Group()

corazon_group = pygame.sprite.Group()

puerta_group = pygame.sprite.Group()




def respawn(width): #LOS ZOMBIES RESPAWNEAN SOLO EN LOS BORDES DEL MAPA
    if width != 0 or width != screen_width:
        height = random.choice([0,screen_height])
        return height
    height = random.randrange(0,screen_height)
    return height
        

def zombies_respawn(number):
    for i in range(number):
        zombie = Zombie('assets/zombie5.png',random.randrange(0,screen_width),respawn(random.randrange(0,screen_width)))
        zombie_group.add(zombie)
        enemies_group.add(zombie)
        
def aguilas_respawn(number):
    for i in range(number):
        aguila = Aguila('assets/aguila.png',random.randrange(0,screen_width),respawn(random.randrange(0,screen_width)))
        enemies_group.add(aguila)
        aguila_group.add(aguila)
        
def boss_respawn(pos_x,pos_y):
    boss = Boss('assets/diablojefe1.png',pos_x, pos_y)
    boss_group.add(boss)
    enemies_group.add(boss)

def prisionero_respawn(number):
    for i in range(number):
        prisionero = Prisionero('assets/prisionero.png',random.randrange(0,screen_width),respawn(random.randrange(0,screen_width)))
        enemies_group.add(prisionero)
        prisionero_group.add(prisionero)

def dragons_respawn(number):
    for i in range(number):
        dragon = Dragon('assets/dragon.png',random.randrange(0,screen_width),respawn(random.randrange(0,screen_width)))
        enemies_group.add(dragon)
        dragon_group.add(dragon)

def fire_zombies_respawn(number):
    for i in range(number):
        fire_zombie = Fire_zombie('assets/zombieFuego.png',random.randrange(0,screen_width),respawn(random.randrange(0,screen_width)))
        enemies_group.add(fire_zombie)
        fire_zombie_group.add(fire_zombie)
        
        
eagle = Player(screen_width/2,screen_height/2)
player_group = pygame.sprite.Group()
player_group.add(eagle)
        
inventory = Inventory()
cross_group.add(inventory)


# BUCLE PRINCIPAL
while running: 
    #MENU PRINCIPAL

    if level == 0:
        
        
        screen.fill('white')
        img_button = pygame.image.load('assets/pressStart.png')
        start_button = Menu.Button(screen_width/2 - 25,screen_height/2,img_button,1)
        
        start_button.draw(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
            
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    level = 1
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
            
    elif level == 7:
        enemies_to_kill = 40

        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        
        background = pygame.transform.scale(background1,(screen_width,screen_height))
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(0,0,0),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(0,0,0),screen_width - 150, 30)
        draw_text(f'Level: {level}',text_font,(0,0,0),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
        
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                zombie_group.update()
                
            if event.type == AGUILAMOVEMENT:
                aguila_group.update()
                
            if event.type == ZOMBIERESPAWN: # APARECEN ZOMBIES HASTA QUE MATE A LOS SUFICIENTES 
                zombies_respawn(2)
                if eagle.kills == enemies_to_kill:
                    pygame.event.set_blocked(ZOMBIERESPAWN)

            
            #PARA PASAR AL SIGUIENTE NIVEL
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN)
                tiempo_cambio_nivel = pygame.time.get_ticks()  
                level = 2
            
            #Para revivir
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
                
            
        eagle.update()       
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        
    elif level == 2:
        enemies_to_kill = 80

        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(0,0,0),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(0,0,0),screen_width - 150, 30)
        
        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            draw_text(f'Level: {level}',text_font,(255,0,0),screen_width/2 - 40, screen_height / 2)
        else:
            draw_text(f'Level: {level}',text_font,(0,0,0),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                zombie_group.update()
                
            if event.type == AGUILAMOVEMENT:
                aguila_group.update()
                
            if event.type == ZOMBIERESPAWN:
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 5000:
                    aguilas_respawn(2)
                    if eagle.kills == enemies_to_kill:
                        pygame.event.set_blocked(ZOMBIERESPAWN)

            
            #PARA PASAR AL SIGUIENTE NIVEL
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN)
                tiempo_cambio_nivel = pygame.time.get_ticks()  
                level = 3
            
            #Para revivir
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
                
            
        eagle.update()       
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        
    elif level == 3:
        enemies_to_kill = 120

        screen.fill('black')
        screen.blit(background,(0,0))
        enemies_group.draw(screen)
        player_group.draw(screen) 
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(0,0,0),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(0,0,0),screen_width - 150, 30)

        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            draw_text(f'Level: {level}',text_font,(255,0,0),screen_width/2 - 40, screen_height / 2)
        else:
            draw_text(f'Level: {level}',text_font,(0,0,0),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                zombie_group.update()
                
            if event.type == AGUILAMOVEMENT:
                aguila_group.update()
                
            if event.type == ZOMBIERESPAWN:
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 5000:
                    aguilas_respawn(1)
                    zombies_respawn(2)
                    if eagle.kills == enemies_to_kill:
                        pygame.event.set_blocked(ZOMBIERESPAWN)

            
            #PARA PASAR AL SIGUIENTE NIVEL
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN)
                tiempo_cambio_nivel = pygame.time.get_ticks()  
                level = 4
            
            #Para revivir
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
                
            
        eagle.update()       
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()     
        
    elif level == 4:
        enemies_to_kill = 150
        
        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        puerta_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(0,0,0),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(0,0,0),screen_width - 150, 30)
        
        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            draw_text(f'Level: {level}',text_font,(255,0,0),screen_width/2 - 40, screen_height / 2)
        else:
            draw_text(f'Level: {level}',text_font,(0,0,0),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                zombie_group.update()
                
            if event.type == AGUILAMOVEMENT:
                aguila_group.update()
                
            if event.type == ZOMBIERESPAWN: 
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 5000:
                    aguilas_respawn(2)
                    zombies_respawn(3)
                    if eagle.kills == enemies_to_kill:
                        pygame.event.set_blocked(ZOMBIERESPAWN)
                    
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                if puerta_no_creada:
                    puerta = Puerta()
                    puerta_group.add(puerta)
                    puerta_no_creada = False
                
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                puerta_no_creada = True
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
            
            
            
        eagle.update()
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        puerta_group.update()
    
    #INFERNO
    #BOSS
    elif level == 5:
        enemies_to_kill = 154
        
        if pygame.time.get_ticks() - tiempo_cambio_nivel > 15000 and (bossCounter == 0 or bossCounter == 1):
            if bossCounter == 0:
                background_inferno = pygame.transform.scale(background2,(screen_width,screen_height))
                pygame.event.set_allowed(ZOMBIERESPAWN)
                boss_respawn(0,0)
                bossCounter += 1
            elif bossCounter == 1:
                boss_respawn(screen_width,screen_height)
                bossCounter += 1
             
        screen.fill('black')
        screen.blit(background_inferno,(0,0))
        
        # IMAGENES AL ENTRAR AL PORTAL
        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            backgroundPortal1 = pygame.transform.scale(backgroundPortal1,(screen_width,screen_height))
            screen.blit(backgroundPortal1,(0,0))
            
        elif pygame.time.get_ticks() - tiempo_cambio_nivel < 10000:
            backgroundPortal2 = pygame.transform.scale(backgroundPortal2,(screen_width,screen_height))
            screen.blit(backgroundPortal2,(0,0))
        
        elif pygame.time.get_ticks() - tiempo_cambio_nivel < 15000:
            if boss_sound_counter == 0:
                boss_sound.play()
                boss_sound_counter = 1
            bossScreamer = pygame.transform.scale(bossScreamer1,(screen_width,screen_height))
            screen.blit(bossScreamer,(0,0))
        
        enemies_group.draw(screen)
        player_group.draw(screen) 
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        fire_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(255,255,255),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(255,255,255),screen_width - 150, 30)
        draw_text(f'Level: BOSS',text_font,(255,255,255),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background_inferno = pygame.transform.scale(background2,(screen_width,screen_height))
        
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == BOSSMOVEMENT:
                boss_group.update()
                
            if event.type == ZOMBIEMOVEMENT:
                prisionero_group.update()
                
            if event.type == ZOMBIERESPAWN: 
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 20000:
                    prisionero_respawn(1)
                    
            if event.type == FIRESPAWN:
                for boss in boss_group:
                    boss.shoot()
            
            
            if event.type == FIREBALLMOVEMENT:
                fire_group.update()

            
            if eagle.bossKills == 2:
                for enemie in enemies_group:
                    enemie.kill()
                puerta_no_creada = True
                level = 6
                
                
                
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                for bullet in bullet_group:
                    bullet.kill()
                puerta_no_creada = True
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                bossCounter = 0
                level = 0
            
            
            
        eagle.update()
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        
    elif level == 6:
        enemies_to_kill = 190
        
        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        background = pygame.transform.scale(background_inferno,(screen_width,screen_height))
        
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        fire_group.draw(screen)
        shuriken_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(255,255,255),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(255,255,255),screen_width - 150, 30)
        
        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            draw_text(f'Level: {level}',text_font,(255,255,255),screen_width/2 - 40, screen_height / 2)
        else:
            draw_text(f'Level: {level}',text_font,(255,255,255),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                enemies_group.update()
                
            if event.type == ZOMBIERESPAWN: 
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 5000:
                    dragons_respawn(1)
                    if eagle.kills == enemies_to_kill:
                        pygame.event.set_blocked(ZOMBIERESPAWN)
                        
            if event.type == DRAGONSHOOTING:
                for dragon in dragon_group:
                    dragon.shoot()
            
            if event.type == DRAGONSTARTSHOOTING:
                for dragon in dragon_group:
                    dragon.shoot_counting = 0
            
            
                    
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                for fire in fire_group:
                    fire.kill()
                level = 7
                
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                puerta_no_creada = True
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
            
            
            
        eagle.update()
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        puerta_group.update()   
        fire_group.update() 
    
    elif level == 1:
        enemies_to_kill = 230
        
        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        background = pygame.transform.scale(background_inferno,(screen_width,screen_height))
        
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        fire_group.draw(screen)
        shuriken_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(255,255,255),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(255,255,255),screen_width - 150, 30)
        
        if pygame.time.get_ticks() - tiempo_cambio_nivel < 5000:
            draw_text(f'Level: {level}',text_font,(255,255,255),screen_width/2 - 40, screen_height / 2)
        else:
            draw_text(f'Level: {level}',text_font,(255,255,255),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                background = pygame.transform.scale(background1,(screen_width,screen_height))
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    eagle.upPressed = True 
                if event.key == pygame.K_a:
                    eagle.leftPressed = True  
                if event.key == pygame.K_d:
                    eagle.rightPressed = True   
                if event.key == pygame.K_s:
                    eagle.downPressed = True
                #Para poner fullscreen apreto L    
                if event.key == pygame.K_l:
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen.get_width(),screen.get_height()),pygame.RESIZABLE)
                        
                if event.key == pygame.K_1:
                    inventory.update1()
                    
                if event.key == pygame.K_2:
                    inventory.update2()
                    
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    eagle.upPressed = False   
                if event.key == pygame.K_a:
                    eagle.leftPressed = False
                if event.key == pygame.K_d:
                    eagle.rightPressed = False
                if event.key == pygame.K_s:
                    eagle.downPressed = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                crosshair.shoot()
                
            if event.type == ZOMBIEMOVEMENT:
                enemies_group.update()
                
            if event.type == ZOMBIERESPAWN: 
                if pygame.time.get_ticks() - tiempo_cambio_nivel > 5000:
                    fire_zombies_respawn(3)
                    if eagle.kills == enemies_to_kill:
                        pygame.event.set_blocked(ZOMBIERESPAWN)
                        
            if event.type == DRAGONSHOOTING:
                for dragon in dragon_group:
                    dragon.shoot()
                for zombie in fire_zombie_group:
                    zombie.shoot()
            
            if event.type == DRAGONSTARTSHOOTING:
                for dragon in dragon_group:
                    dragon.shoot_counting = 0
                for zombie in fire_zombie_group:
                    zombie.shoot_counting = 0
            
            
                    
            if eagle.kills > enemies_to_kill:
                for enemie in enemies_group:
                    enemie.kill()
                for fire in fire_group:
                    fire.kill()
                level = 0
                
            if eagle.lifes == 0:
                for enemie in enemies_group:
                    enemie.kill()
                for corazon in corazon_group:
                    corazon.kill()
                puerta_no_creada = True
                pygame.event.set_allowed(ZOMBIERESPAWN) #Esto es por si se habian matado a los zombies suficientes pero se muere antes de llegar al siguiente nivel
                level = 0
            
            
            
        eagle.update()
        cross_group.update()#SE ACTUALIZA EN CADA FRAME
        corazon_group.update()
        shuriken_group.update()
        puerta_group.update()   
        fire_group.update() 
        
        
        
    pygame.display.flip()        
    clock.tick(60) #Va a 60fps
        
                    