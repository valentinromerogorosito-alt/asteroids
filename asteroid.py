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
        parent_radius = self.radius
        parent_velocity = self.velocity
        parent_postion = self.position
        self.kill()

        if parent_radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            velocity_one = parent_velocity.rotate(rand_angle) * 1.2
            velocity_two = parent_velocity.rotate(-rand_angle) * 1.2
            smaller_radius = parent_radius - ASTEROID_MIN_RADIUS
            asteroid_one = Asteroid(parent_postion.x, parent_postion.y, smaller_radius)
            asteroid_two = Asteroid(parent_postion.x, parent_postion.y, smaller_radius)
            asteroid_one.velocity = velocity_one
            asteroid_two.velocity = velocity_two


