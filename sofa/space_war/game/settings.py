import pygame
import os

from configuration import config as cfg
from .button import Button
from .record import load_count, save, load_score

def settings_menu():
    #тут короче выключение той музыки и загрузка этой
    pygame.mixer.music.load(cfg.music_loader["start_track"])
    pygame.mixer.music.set_volume(0.15)
    pygame.mixer.music.play(-1)

    button_contunie = Button("Продолжить игру", cfg.HEIGHT // 2 - 50, 300, [11, 11, 41])
    
    while cfg.setting:
        #показ заднего фона
        cfg.screen.blit(cfg.setting_image, (0, 0))

        button_contunie.draw([255, 190, 105])

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cfg.running = False
                cfg.new_game = False
                cfg.setting = False

            if button_contunie.is_clicked(event):
                pygame.mixer.music.stop()
                cfg.running = True
                cfg.setting = False

        pygame.display.flip()
        cfg.clock.tick(60)


# настройки (отдельный экран) - ползунок громкости музыки 100% - макс что прямо сейчас в наших значениях. 
# в настройках если нажать на кнопку вернуться к игре то игра сохранится и запустится без паузы
# изменяется по 20, т.е. 100-80-60-40-20-0.
# ползунок громкости звуков. тоже самое но на выстрел и прочее.
# вместо текста с управлением можно сделать анимацию на WS, E и т.д.