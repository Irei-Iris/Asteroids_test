import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        rotated_vector1 = self.velocity.rotate(rand_angle)
        rotated_vector2 = self.velocity.rotate(-rand_angle)
        child_size = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position.x, self.position.y, child_size)
        new_asteroid2 = Asteroid(self.position.x, self.position.y, child_size)
        new_asteroid1.velocity = rotated_vector1 * 1.2
        new_asteroid2.velocity = rotated_vector2 * 1.2
