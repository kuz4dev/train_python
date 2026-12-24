from game import config as cfg
from game import Button

import pygame

# что регулируется в настройках игры
# 1 - звук
# 2 - цвета
# 3 - скорость
# 4 - управление

# volume_button = 

# база - сделать кнопку на каком-то экране по котором можно будет изменить настройки
# сделать отдельный экран с другим фоном
# сделать возврат к экрану из которого мы вызывали настройки (кнопка "вернуться к игре" или "назад")

end_settings_button = Button((813, 504), 35, color=(150, 70, 200), filled=True)

def show_settings(screen, background_place, clock):
    while cfg.settings:
        screen.blit(background_place, (0, 0))
        end_settings_button.draw(screen)

        for event in pygame.event.get():
            if end_settings_button.is_clicked(event):
                cfg.settings = False
                cfg.start_screen = True


        pygame.display.flip()        
        clock.tick(60)