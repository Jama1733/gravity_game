import pygame
import random
from screeninfo import get_monitors
from classes import *
import time

class Game():

    G = 5

    planet_size = 150
    ship_size = 50
    starting_distance = 60

    sprites_gravitating = pygame.sprite.Group()
    sprites_gravitated = pygame.sprite.Group()
    sprites_all = pygame.sprite.Group()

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
        self.FPS = 20
        black = (0, 0, 0)
        self.background_color = black
        self.running = True

        self.scale = 1.0
        self.max_scale = 4.0
        self.min_scale = .25
        self.scale_factor = 1.15
        self.translation = (0,0)
        self.dragging = False

        self.debug_on = False
        self.show_grid = True
        
        self.generate_bodies()

    def generate_bodies(self):
        width = 5
        height = int(width*self.screen_height/self.screen_width)
        for i in range(width):
            for j in range(height):
                Body(self.sprites_gravitated, self.sprites_gravitating, self.sprites_all, position=(int(self.screen_width/width*(i+1/2)), int(self.screen_height/height*(j+1/2))), image= r"images\dust.png", size=(50,50), velocity= pygame.Vector2(random.randint(0,10), random.randint(0,10)), mass= 10)

    def run(self):
        while self.running:
            
            self.create_grid()

            self.handle_events()

            self.do_physics()

            self.draw()

            self.clock.tick(self.FPS)

    def create_grid(self):
        limit = 10**5
        min_x = limit
        min_y = limit
        max_x = limit * -1
        max_y = limit * -1
        for sprite in self.sprites_all:
            if sprite.x < min_x: min_x = sprite.x
            if sprite.x > max_x: max_x = sprite.x
            if sprite.y < min_y: min_y = sprite.y
            if sprite.y > max_y: max_y = sprite.y
        min_x = int(min_x)
        min_y = int(min_y)
        max_x = int(max_x)
        max_y = int(max_y)
        width = max_x - min_x
        height = max_y - min_y
        origin = min_x, min_y
        self.position_grid = Grid(origin, width, height)

    def adjust_position(self, position):
        new_center = (self.center[0] + self.translation[0], self.center[1] + self.translation[1])
        new_position = (position[0] + self.translation[0], position[1] + self.translation[1])
        x = new_position[0] - new_center[0]
        y = new_position[1] - new_center[1]
        x *= self.scale
        y *= self.scale
        x = new_center[0] + x
        y = new_center[1] + y
        return (int(x), int(y))

    def handle_events(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEWHEEL:
                roll = event.y
                if roll > 0 and self.scale < self.max_scale:
                    self.scale *= self.scale_factor
                if roll < 0 and self.scale > self.min_scale:
                    self.scale /= self.scale_factor
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.dragging = True
            if event.type == pygame.MOUSEBUTTONUP:
                self.dragging = False
            if self.dragging == True:
                motion = pygame.mouse.get_rel()
                self.translation = (self.translation[0] + motion[0], self.translation[1] + motion[1])
            pygame.mouse.get_rel()
    
    def do_physics(self):
        for attractor in self.sprites_gravitating:
            for attracted in self.sprites_gravitated:
                if attractor == attracted:
                    continue
                attractor_position_vector = pygame.math.Vector2(attractor.position)
                attracted_position_vector = pygame.math.Vector2(attracted.position)
                vector_towards_attractor = attractor_position_vector - attracted_position_vector
                unit_vector_towards_attractor = vector_towards_attractor.normalize()
                acceleration = unit_vector_towards_attractor * self.G * attractor.mass / vector_towards_attractor.length()
                attracted.velocity += acceleration
                attracted.set_position(attracted.position + attracted.velocity * 1/self.FPS)

                self.debug_panel.append(f"attracted velocity x: {attracted.velocity.x}")
                self.debug_panel.append(f"attracted velocity y: {attracted.velocity.y}")
                self.debug_panel.append(f"attracted position: {attracted.position}")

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
        if self.debug_on:
            self.debug()

        for sprite in self.sprites_all:
            sprite.image = pygame.transform.scale(sprite.image_file, tuple(map(lambda s: s*self.scale, sprite.size)))
            sprite.rect = sprite.image.get_rect(center=self.adjust_position(sprite.position))
        
        self.sprites_gravitated.draw(self.screen)
        self.sprites_gravitating.draw(self.screen)
        if self.show_grid:
            self.position_grid.scale = self.scale
            self.position_grid.draw(self.screen, self.adjust_position)

        pygame.display.update()
        pygame.display.flip()

game = Game()
game.run()