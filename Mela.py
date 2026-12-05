import random
import pygame

class mela_c():
    def __init__(self, image, screen_width, screen_height):
        self.x = random.randint(0,screen_width)                        # dimensione random da 0 fino alla larghezza massima dello schermo di gioco
        self.y = random.randint(0,screen_height - 55)                       # non devono comparire sotto al pavimento (altezza schermo - altezza pavimento)
        self.image = image
        self.rect = self.image.get_rect(center = (self.x,self.y)) # creo un rettangolo intorno all'oggetto
        self.attrib = ''
    
    def disegna(self,screen):
        """disegna la mela con il suo rettangolo
        """
        screen.blit(self.image,self.rect)
    
    # def check_collision(self): 
    #     """controllo la collisione tra personaggi e mele
    #     """
    #     if MainCharacter.rect.colliderect(self.rect):
    #         self.attrib = (str(self.__getattribute__))          # ricavo un id della mela che ha generato la collisione
    #         mangia_mela()

    #     if bowserobj.rect.colliderect(self.rect):
    #         self.attrib = (str(self.__getattribute__))          # ricavo un id della mela che ha generato la collisione
    #         mangia_mela_bowser()

    