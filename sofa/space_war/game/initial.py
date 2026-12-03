import pygame
import os

from configuration import config as cfg
from .button import Button
from .record import load


# пока показывает начальный экран
def initial_screen():
    
    pygame.mixer.music.load(cfg.music_loader["start_track"])
    pygame.mixer.music.set_volume(0.15)
    pygame.mixer.music.play(-1)

    button_start = Button("Играть", cfg.HEIGHT // 2 - 50, 300, [11, 11, 41])
    button_load = Button("Загрузить игру", cfg.HEIGHT // 2, 300 + 30, [11, 11, 41])
    
    while cfg.initial_window:
        #показ заднего фона
        cfg.screen.blit(cfg.start_background_image, (0, 0))

        button_start.draw([255, 190, 105])
        button_load.draw([255, 190, 105])

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cfg.initial_window = False
                cfg.new_game = False
                
            if button_start.is_clicked(event):
                cfg.load_saved_game = False
                #закрытие начального окна
                cfg.paused = False
                cfg.initial_window = False
                #открытие игры
                cfg.running = True
                
                pygame.mixer.music.stop()
                #музыка
                pygame.mixer.music.load(cfg.music_loader["main_track"])
                pygame.mixer.music.set_volume(0.15)
                pygame.mixer.music.play(-1)

            if button_load.is_clicked(event):
                cfg.load_saved_game = True
                cfg.initial_window = False
                cfg.running = True
                cfg.paused = True
                                
                pygame.mixer.music.stop()
                #музыка
                pygame.mixer.music.load(cfg.music_loader["main_track"])
                pygame.mixer.music.set_volume(0.15)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.pause()
                #загружается игра со значениями из инфо, на паузе
                #если кнопка сохранения нажата на паузе, загружается начальный экран

        pygame.display.flip()
        cfg.clock.tick(60)