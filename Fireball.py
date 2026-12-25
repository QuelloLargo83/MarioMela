import pygame

class Fireball():
    def __init__(self, x, y, speed,image):
        super().__init__()
        self.image = pygame.image.load(image).convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed
        self.collision = False
    
    def move(self, dx, dy):
        # lo speed segue il verso di dx: a sinistra la fireball va indietro quanto a destra va avanti
        self.rect.x += dx + (self.speed if dx >= 0 else -self.speed)
        self.rect.y += dy + self.speed
        if self.rect.right < 0 or self.rect.left > pygame.display.get_surface().get_width():
            self.kill()
        if self.rect.bottom < 0 or self.rect.top > pygame.display.get_surface().get_height():
            self.kill()

    def disegna(self, screen):
        screen.blit(self.image, self.rect)

    def disegna_flip(self, screen):
        flipped_image = pygame.transform.flip(self.image, True, False)
        screen.blit(flipped_image, self.rect)

    def kill(self):
        pass

    def check_collision(self, other_rect):
        if not hasattr(self, 'collision'):
            self.collision = False
        if self.rect.colliderect(other_rect):
            self.collision = True
        else:
            self.collision = False
        return self.collision