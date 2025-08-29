import pygame
from constants import *
from circleshape import CircleShape
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.split_sound = pygame.mixer.Sound("Wav/Explosion_04.wav")

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        self.split_sound.play()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        newAngle = random.uniform(20,50)
        new1 = self.velocity.rotate(newAngle)
        new2 = self.velocity.rotate(-newAngle)
        newRad = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, newRad)
        asteroid1.velocity = new1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, newRad)
        asteroid2.velocity = new2 * 1.2