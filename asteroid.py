import pygame
import random

from logger import log_event

from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        
        new_angle = random.uniform(20, 50)
        velocity_first_child = self.velocity.rotate(new_angle) * ASTEROID_CHILD_SPEED_INCREASE_FACTOR
        velocity_second_child = self.velocity.rotate(-new_angle) * ASTEROID_CHILD_SPEED_INCREASE_FACTOR

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_child = Asteroid(self.position.x, self.position.y, new_radius)
        first_child.velocity = velocity_first_child

        second_child = Asteroid(self.position.x, self.position.y, new_radius)
        second_child.velocity = velocity_second_child