import pygame
from screeninfo import get_monitors
from classes import *

class Game():

    sprites = pygame.sprite.Group()

    def __init__(self):
        pygame.init()

        monitor = get_monitors()[0]
        self.screen_width = monitor.width
        self.screen_height = monitor.height
        self.screen = pygame.display.set_mode((((self.screen_width, self.screen_height-80))))
        self.clock = pygame.time.Clock()
        self.FPS = 60
        black = (0, 0, 0)
        self.background_color = black
        self.running = True

        self.make_bodies()

    def run(self):
        while self.running:

            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            self.draw()

            self.clock.tick(self.FPS)

    def make_bodies(self):
        planet = Body(self.sprites, position=(self.screen_width//2, self.screen_height//2), image="images\planet_1.png", size=(200,200))

    def draw(self):
        for sprite in self.sprites:
            pygame.Surface.blit(self.screen, sprite.image, sprite.rect)
        pygame.display.update()
        pygame.display.flip()

game = Game()
game.run()