import pygame


class Cherry():
    def __init__(self, image, x, y):
        self.x = x
        self.y = y
        self.gameImage = pygame.image.load(image).convert_alpha()
        self.rect = self.gameImage.get_rect(center = (self.x,self.y))

    def disegna(self, screen):
        screen.blit(self.gameImage, self.rect)

    