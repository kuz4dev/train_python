from configuration import config as cfg
import pygame
import random

class Meteorit:
    def __init__(self, x=None, y=None, speed=None, angle=None, rotation_speed=None):
        #радиус метеорита
        self.radius = cfg.meteorit_radius
        #картинка
        self.image = cfg.meteorit_image
        
        # x метеорита
        self.x = x if x is not None else cfg.WIDTH + self.radius
        # y метеорита
        self.y = y if y is not None else random.randint(self.radius + cfg.header_image_size + 2 * cfg.header_indent, cfg.HEIGHT - self.radius)
        #скорость метеорита
        self.speed = speed if speed is not None else random.randint(3, 7)
        # угол поворота метеорита
        self.angle = angle if angle is not None else random.randint(0, 360)
        # скорость вращения метеорита и выбор направления вращения
        self.rotation_speed =  rotation_speed if rotation_speed is not None else random.choice([-1, 1]) * self.speed
        
    @property
    def rect(self):
        return pygame.Rect(self.x - self.radius // 2, self.y - self.radius // 2, self.radius, self.radius)

    def draw(self):
        rotated = pygame.transform.rotate(self.image, self.angle)
        rotated_rect = rotated.get_rect(center=(self.x, self.y))
        cfg.screen.blit(rotated, rotated_rect)
        
    def move(self):
        self.x -= self.speed
        self.angle = (self.angle + self.rotation_speed) % 360
        
        
    def to_dict(self):
        return {
            "x": self.x,
            "y": self.y,
            "speed": self.speed,
            "angle": self.angle,
            "rotation_speed": self.rotation_speed
        }
        
