import pygame
import random
from screeninfo import get_monitors
from classes import *

class Game():

    G = 5

    planet_size = 150
    ship_size = 50
    starting_distance = 60

    sprites_gravitating = pygame.sprite.Group()
    sprites_gravitated = pygame.sprite.Group()

    debug_panel = []

    def __init__(self):
        pygame.init()

        pygame.font.init()
        fonts = pygame.font.get_fonts()
        self.font_size = 20
        self.font = pygame.font.SysFont(random.choice(fonts), self.font_size)

        monitor = get_monitors()[0]
        self.screen_width = monitor.width
        self.screen_height = monitor.height-80
        self.center = (self.screen_width//2, self.screen_height//2)
        self.screen = pygame.display.set_mode((self.center[0]*2, self.center[1]*2))
        self.clock = pygame.time.Clock()
        self.FPS = 60
        black = (0, 0, 0)
        self.background_color = black
        self.running = True

        self.grid_width = 20
        self.grid_height = int(self.grid_width*self.screen_height/self.screen_width)
        self.position_grid = [[pygame.sprite.Group for i in range(self.grid_width)] for j in range(self.grid_height)]

        self.make_bodies()

    def run(self):
        while self.running:

            self.handle_events()

            self.do_physics()

            self.draw()

            self.clock.tick(self.FPS)

    def make_bodies(self):
            planet = Body(self.sprites_gravitating, position=self.center, image=r'images\planet_1.png', size=(self.planet_size, self.planet_size))
            spaceship = Body(self.sprites_gravitated, position= (self.center[0], self.center[1] - self.planet_size - self.starting_distance), image=r'images\rocket_ship.png', size=(self.ship_size, self.ship_size), velocity=pygame.math.Vector2(170,0))

    def handle_events(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
    
    def do_physics(self):
        for attractor in self.sprites_gravitating:
            for attracted in self.sprites_gravitated:
                attractor_position_vector = pygame.math.Vector2(attractor.position)
                attracted_position_vector = pygame.math.Vector2(attracted.position)
                vector_towards_attractor = attractor_position_vector - attracted_position_vector
                unit_vector_towards_attractor = vector_towards_attractor.normalize()
                acceleration = unit_vector_towards_attractor * self.G * attractor.mass / vector_towards_attractor.length()
                attracted.velocity += acceleration
                attracted.set_position(attracted.position + attracted.velocity * 1/self.FPS)

                self.debug_panel.append(f"attracted velocity x: {attracted.velocity.x}")
                self.debug_panel.append(f"attracted velocity y: {attracted.velocity.y}")
                self.debug_panel.append(f"attracted position: {attracted.position.x}")

    def debug(self):
        vertical_offest = 0
        for display in self.debug_panel:
            text = self.font.render(display, True, "white")
            pygame.Surface.blit(self.screen, text, (0, vertical_offest))
            vertical_offest += self.font_size
        self.debug_panel = []

    def draw(self):
        self.screen.fill(self.background_color)

        # debug panel
        self.debug()

        self.sprites_gravitated.draw(self.screen)
        self.sprites_gravitating.draw(self.screen)

        pygame.display.update()
        pygame.display.flip()

game = Game()
game.run()