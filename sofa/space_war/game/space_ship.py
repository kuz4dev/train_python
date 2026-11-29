from configuration import config as cfg
from .record import load_lives, save, load_spaceship_coordinates
import pygame

class Spaceship:
    def __init__(self):
        self.width = cfg.spaceship_width
        self.height = cfg.spaceship_height
        self.image = cfg.spaceship_image
        self.speed = cfg.spaceship_speed
        
        if cfg.load_saved_game:
            self.x, self.y = load_spaceship_coordinates()
            self.lives = load_lives()
        else:
            self.x = cfg.spaceship_x
            self.y = cfg.spaceship_y
            self.lives = cfg.lives
            
        self.clamp_to_screen()

    
    # отображение прямоугольника (размеры) корабля
    @property
    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    # смотрит жив ли корабль
    @property
    def is_alive(self):
        return self.lives > 0
    
    # отображение корабля
    def draw(self):
        cfg.screen.blit(self.image, (self.x, self.y))
        
    # перемещение верх-вниз
    def move(self, keys):
        if pygame.KSCAN_W in keys or pygame.KSCAN_UP in keys:
            self.y -= self.speed
        if pygame.KSCAN_S in keys or pygame.KSCAN_DOWN in keys:
            self.y += self.speed
            
        self.clamp_to_screen()

    # ограничение экрана
    def clamp_to_screen(self):
        if self.y < cfg.header_image_size + 2 * cfg.header_indent:
            self.y = cfg.header_image_size + 2 * cfg.header_indent
        if self.y > cfg.HEIGHT - self.height:
            self.y = cfg.HEIGHT - self.height
            
    # Ведем не полноценную стрельбу, а просто создаем снаряд и возвращаем его координаты
    def shoot(self):
        return {"x": self.x + self.width, "y": self.y + (self.height // 2)}

    # уменьшает жизни при попадании метеорита и возвращает True если корабль жив, False если корабль уничтожен
    def minus_lives(self):
        self.lives -= 1
        save(lives=self.lives)
        return self.is_alive