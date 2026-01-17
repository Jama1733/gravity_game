import pygame
from math import ceil

class Body(pygame.sprite.Sprite):

    def __init__(self, *groups, position : tuple, image : str, size : tuple, velocity = pygame.math.Vector2(0,0), mass = 120):
        super().__init__(*groups)
        self.position = position
        self.x = position[0]
        self.y = position[1]
        self.size = size
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.size)
        self.image_file = self.image
        self.rect = self.image.get_rect(center=position)
        self.mass = mass
        self.velocity = velocity

    def set_position(self, pos : tuple):
        self.position = pos
        self.x = pos[0]
        self.y = pos[1]
        self.rect = self.image.get_rect(center=pos)
        
    def set_x(self, x : int):
        self.x = x
        self.position = (self.x, self.y)
        self.rect = self.image.get_rect(center=self.position)

    def set_y(self, y : int):
        self.y = y
        self.position = (self.x, self.y)
        self.rect = self.image.get_rect(center=self.position)

class Grid():
    def __init__(self, origin, pixel_width, pixel_height):
        self.origin = origin
        self.pixel_width = pixel_width
        self.pixel_height = pixel_height

        self.width = 5
        self.height = ceil(self.width * self.pixel_height/self.pixel_width)
        self.grid = [[pygame.sprite.Group() for j in range(self.height)] for i in range(self.width)]

    def __getitem__(self, position):
        x = position[0]
        y = position[1]
    
    def draw(self, screen, adjust_position):
        buffer = 5
        color = "red"

        scaled_pixel_width = self.pixel_width * self.scale
        scaled_pixel_height = self.pixel_height * self.scale
        self.origin = adjust_position(self.origin)
        # columns
        xi, xf = self.origin[0], self.origin[0] + int(scaled_pixel_width)
        step = int(scaled_pixel_width/self.width)
        for i in range(xi, xf + buffer, step):
            start = (i, self.origin[1])
            end = (i, self.origin[1] + scaled_pixel_height)
            pygame.draw.line(screen, color, start, end)
        # rows
        yi, yf = self.origin[1], self.origin[1] + int(scaled_pixel_height)
        step = int(scaled_pixel_height/self.height)
        for j in range(yi, yf + buffer, step):
            start = (self.origin[0], j)
            end = (self.origin[0] + scaled_pixel_width, j)
            pygame.draw.line(screen, color, start, end)