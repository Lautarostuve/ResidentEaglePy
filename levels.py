from typing import Any
import pygame
import random
import ResidentEagle

def level3():
        screen.fill('black')
        screen.blit(background,(0,0))# blit posiciona la imagen del background dentro del espacio de screen.
        enemies_group.draw(screen)
        player_group.draw(screen) #dibuja el grupo de player.
        cross_group.draw(screen)
        corazon_group.draw(screen)
        shuriken_group.draw(screen)
        
        draw_text(f'Lifes: {eagle.lifes}',text_font,(0,0,0),30,30)
        draw_text(f'Kills: {eagle.kills}',text_font,(0,0,0),screen_width - 100, 30)
        draw_text(f'Level: {level}',text_font,(0,0,0),screen_width/2 - 40, 30)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                screen_height = event.h
                screen_width = event.w
                        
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
                if eagle.kills == 40:
                    pygame.event.set_blocked(ZOMBIERESPAWN)

            
            #PARA PASAR AL SIGUIENTE NIVEL
            if eagle.kills > 40:
                for enemie in enemies_group:
                    enemie.kill()
                pygame.event.set_allowed(ZOMBIERESPAWN)  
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
            
    