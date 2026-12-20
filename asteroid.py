import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen , "white" , self.position ,  self.radius , LINE_WIDTH)

    def update(self, dt:float):
        self.position += self.velocity * dt

    def split(self):

        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20 ,50)
            asteroid1_angle = self.velocity.rotate(random_angle)
            asteroid2_angle = self.velocity.rotate(-random_angle)
            s_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            
            s_asteroid_1 = Asteroid(self.position.x , self.position.y , s_asteroid_radius)
            s_asteroid_1.velocity = asteroid1_angle * 1.2

            s_asteroid_2 = Asteroid(self.position.x , self.position.y , s_asteroid_radius)
            s_asteroid_2.velocity = asteroid2_angle * 1.2
