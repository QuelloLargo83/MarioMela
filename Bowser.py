import re

import pygame
import cfg
import random
from PowerBar import PowerBar
from Fireball import Fireball

class Bowser():
    def __init__(self, image, x,y, InitMov, actualtimer):
        self.dis = pygame.image.load(image)
        self.x = x                        
        self.y = y
        self.Xinit = x # mem posizione iniziale
        self.Yinit = y # mem posizione iniziale
        self.collision = 0
        self.InitMov = InitMov
        self.InitMovMem = InitMov # mem init mov                     
        self.actualtimer = actualtimer
        self.rect = self.dis.get_rect(center = (self.x,self.y)) # creo un rettangolo intorno all'oggetto
        self.PowerBar = PowerBar(100)
        self.FireballActive = False
        self.Fireball = Fireball(self.x, self.y, self.InitMov,cfg.FIREBALL_IMG)
        self.limitFireballPower = cfg.BOWSER_POWER_LEVEL_THRESHOLD # limite della percentuale di potenza necessaria per attivare la fireball
        self.Fireballs = []
        self.left = False
        self.direzione = 1
    
    def disegna(self, screen):
        # disegno una sola versione di bowser: flip se è girato a sinistra, altrimenti normale
        if self.left:
            self.disegna_flip(screen)
        else:
            screen.blit(self.dis,self.rect)
        PowerBarWidth = 600
        self.PowerBar.disegna(screen,screen.get_width()/2- PowerBarWidth/2, 20, PowerBarWidth, 40)

        if self.PowerBar.current_power >= self.limitFireballPower:
            #  print("Fireball activated")
             self.FireballActive = True

        if self.left:
            # if self.FireballActive:
            #     self.Fireball.disegna_flip(screen)
            fireballDirection = -1
        else:
            fireballDirection = 1
    
        # print(f"Current orientation: {'left' if self.left else 'right'}")

        # una fireball alla volta: ne lancio una nuova solo quando la precedente è uscita dallo schermo
        if self.FireballActive and not self.Fireballs:
            #  print(f"Fireball active at timer: {self.actualtimer}")
             self.Fireballs.append(Fireball( fireballDirection * 50 + self.rect.centerx, self.rect.centery , self.InitMov,cfg.FIREBALL_IMG, fireballDirection))

        # ogni fireball usa la direzione con cui è stata lanciata, non quella attuale di bowser
        for fb in self.Fireballs:
            if fb.direction < 0:
                fb.disegna_flip(pygame.display.get_surface())
            else:
                fb.disegna(pygame.display.get_surface())
            fb.move(self.InitMov * fb.direction, 1 * fb.direction)

        self.Fireballs = [fb for fb in self.Fireballs if fb.alive]

  
    def disegna_flip(self, screen):
        flipped_dis = pygame.transform.flip(self.dis, True, False)
        screen.blit(flipped_dis, self.rect)

    def check_collision(self,other_rect): 
        """controllo la collisione con il personaggio
        """
    
        if other_rect.colliderect(self.rect):
            self.collision = 1

        return self.collision
    
    def random_move(self, dir):
        """gestione movimento casuale di bowser
        """
        match dir:
            case 1: #right
                self.rect.centerx += self.InitMov
                self.left = False
            case 2: #left
                self.rect.centerx -= self.InitMov
                self.left = True
            case 3: #up
                self.rect.centery += self.InitMov
            case 4: #down
                self.rect.centery -= self.InitMov
        

    def movement_limits(self, screen_width):
        """impone movimenti limitati a bowser nello schermo

        Args:
            screen_width (_type_): larghezza schermo
        """
        #############################
        ## LIMITI MOVIMENTI BOWSER ###
        #############################
        #scorrimento infinito a sx
        if self.rect.right <= 0: 
                self.rect.right = screen_width-1
        # scorrimento a dx infinito
        if self.rect.right >= screen_width:
                self.rect.left = 1
        #mario non puo andare sotto il pavimento
        if self.rect.bottom >= self.y + self.rect.height/2 +1:
                self.rect.centery = self.y 
        #mario non puo uscire da sopra        
        if self.rect.top <=0:
                self.rect.top = 0
    
    def reinitMovDisplacement(self):
        """reset range movimento bowser
        """
        self.InitMov = self.InitMovMem
    
    # def mangia_mela(self, mele_array, _mela_sound):
    #     """definisce cosa succede quando bowser mangia una mela

    #     Args:
    #         mele_array (array of mela obj): array con le mele create a schermo
    #         _mela_sound (pygame.sound): suono da riprodurre alla collisione
    #     """
    #     for i in range(len(mele_array)):
    #         if mele_array[i].attrib != '':      # ho inizializzato vuoto quindi quando viene assegnato qualcosa è l'id della mela che ha generata la collisione
    #             idx_mela_collisione = i     # appoggio id della mela che ha generato collisione
        
    #     del mele_array[idx_mela_collisione]   # cancello solo la mela che ha generato la collisione  
                   
    #     _mela_sound.play()         # suono
    #     self.InitMov += 2          # aumenta la velocita di movimento di bowser
    #     self.update_power_bar(10)  # aumenta la barra di potenza di bowser di 10 unità

    def update_power_bar(self, amount):
        """aggiorna la barra di potenza di bowser

        Args:
            amount (int): quantità di potenza da aggiungere
        """
        self.PowerBar.increase_power(amount)
        # print(f"Updated power: {self.PowerBar.current_power}")

    def reset_power_bar(self):
        """reset della barra di potenza di bowser
        """
        self.PowerBar.current_power = 0
            