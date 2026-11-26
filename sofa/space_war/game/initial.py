import pygame
import os

from configuration import config as cfg
from .button import Button
from .record import load


# пока показывает начальный экран
def initial_screen():
    button_start = Button("Играть")
    button_load = Button("Загрузить игру")
    
    while cfg.initial_window:
        #показ заднего фона
        cfg.screen.blit(cfg.start_background_image, (0, 0))

        button_start.draw()
        button_load.draw()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cfg.initial_window = False
                cfg.new_game = False
                
            if button_start.is_clicked(event):
                #закрытие начального окна
                cfg.initial_window = False
                #открытие игры
                cfg.running = True
                
                #музыка
                pygame.mixer.music.load(cfg.music_loader["main_track"])
                pygame.mixer.music.set_volume(0.15)
                pygame.mixer.music.play(-1)

        pygame.display.flip()
        cfg.clock.tick(60)