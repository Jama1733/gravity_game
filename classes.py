import pygame

class Body(pygame.sprite.Sprite):
    def __init__(self, *groups, position : tuple, image : str, size : tuple):
        super().__init__(*groups)
        self.position = position
        self.size = size
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.size)
        self.rect = self.image.get_rect(center=position)