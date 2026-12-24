import pygame
import math

class Button():
    def __init__(self, center, radius, color=(235,199,245), filled=False):
            self.color = color
            self.center = center
            self.radius = radius
            self.filled = filled
            # 0 - полностью прозрачный, 255 - полностью непрозрачный
            self.normal_surf, self.normal_rect = self._make_glow(extra_radius=4, max_alpha=50)
            self.hover_surf, self.hover_rect = self._make_glow(extra_radius=9, max_alpha=255)
            
    def _make_glow(self, extra_radius, max_alpha):
        glow_radius = self.radius + extra_radius
        size = glow_radius * 2
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        center = (glow_radius, glow_radius)
        
        for i in range(extra_radius, 0, -1):
            alpha = max_alpha * (i / extra_radius)
            
            pygame.draw.circle(surf, (*self.color, int(alpha)), center, self.radius + i, 2)
            
        if self.filled:
            pygame.draw.circle(surf, (*self.color, 255), center, self.radius, 0)
        else:
            pygame.draw.circle(surf, (*self.color, max_alpha), center, self.radius, 2)
        
        return surf, surf.get_rect(center=self.center)
            
    @property
    def is_hovered(self):
        # pygame.mouse.get_pos() возвращает текущее положение мыши в виде кортежа (x, y)
        return math.dist(pygame.mouse.get_pos(), self.center) <= self.radius

    def draw(self, screen):
        if self.is_hovered:
            screen.blit(self.hover_surf, self.hover_rect)
        else:
            screen.blit(self.normal_surf, self.normal_rect)

    def is_clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.is_hovered)
    