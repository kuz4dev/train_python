import pygame
import os

from configuration import config as cfg

class Button():
    def __init__(self, text, y = cfg.button_y, x = cfg.button_x, image_button = None, text_color=(255, 255, 255), indent = 20, size = (50, 50)):
        self.font = cfg.font
        self.text = text
        self.text_color = text_color
        self.x = x
        self.y = y
        
        if image_button is not None:
            img = pygame.image.load(os.path.join(cfg.ASSETS_DIR, image_button)).convert_alpha()
            self.width, self.height = size
            self.image_button = pygame.transform.scale(img, (self.width, self.height))
        else:
            self.image_button = None
            text_width, text_height = self.font.size(text)
            self.width = max(cfg.button_width, text_width + indent)
            self.height = max(cfg.button_height, text_height + indent)
        
        
    @property
    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, color=(37, 10, 20)):
        if self.image_button is not None:
            cfg.screen.blit(self.image_button, self.rect)
        else:
            pygame.draw.rect(cfg.screen, color, self.rect)
            text_surface = self.font.render(self.text, True, self.text_color)
            text_rect = text_surface.get_rect(center=self.rect.center)
            cfg.screen.blit(text_surface, text_rect)

    def is_clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))
 