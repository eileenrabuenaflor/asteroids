from circleshape import CircleShape
import pygame
import random
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        rect = pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        rand_angle = random.uniform(20, 50)
        pos_angle = self.velocity.rotate(rand_angle)
        neg_angle = self.velocity.rotate(-rand_angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        x, y = self.position.x, self.position.y
        new1 = Asteroid(x, y, new_rad)
        new1.velocity = pos_angle * 1.2
        new2 = Asteroid(x, y, new_rad)
        new2.velocity = neg_angle * 1.2
        
    