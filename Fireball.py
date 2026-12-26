import pygame

class Fireball():
    def __init__(self, x, y, speed,image, direction=1):
        super().__init__()
        self.image = pygame.image.load(image).convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed
        self.direction = direction # 1 destra, -1 sinistra: resta quella con cui è stata lanciata
        self.collision = False
        self.alive = True
    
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
        self.alive = False

    def increase_speed(self, amount):
        self.speed += amount

    def check_collision(self, other_rect):
        if not hasattr(self, 'collision'):
            self.collision = False
        if self.rect.colliderect(other_rect):
            self.collision = True
        else:
            self.collision = False
        return self.collision