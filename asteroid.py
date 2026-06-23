import pygame
import random
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    ASTEROID_MIN_RADIUS,
)
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def split(self) -> None:
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        first_vector = self.velocity.rotate(angle)
        second_vector = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position, self.position, new_radius)
        a2 = Asteroid(self.position, self.position, new_radius)
        a1.velocity = first_vector * 1.2
        a2.velocity = second_vector * 1.2


    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt