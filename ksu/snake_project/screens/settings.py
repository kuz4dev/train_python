from game import config as cfg
from game import Button

# что регулируется в настройках игры
# 1 - звук
# 2 - цвета
# 3 - скорость
# 4 - управление

# volume_button = 

def show_settings(screen, background_place):
    while cfg.settings:
        screen.blit(background_place, (0, 0))