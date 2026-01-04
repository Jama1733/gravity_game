import pygame

class Body(pygame.sprite.Sprite):

    def __init__(self, *groups, position : tuple, image : str, size : tuple, velocity = pygame.math.Vector2(0,0), mass = 120):
        super().__init__(*groups)
        self.position = position
        self.x = position[0]
        self.y = position[1]
        self.size = size
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.size)
        self.rect = self.image.get_rect(center=position)
        self.mass = mass
        self.velocity = velocity

    def set_position(self, pos : tuple):
        self.position = pos
        self.x = pos[0]
        self.y - pos[1]
        self.rect = self.image.get_rect(center=pos)