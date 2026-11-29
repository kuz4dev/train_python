import pygame

from configuration import config as cfg

from game import (
    initial_screen,
    gameover_screen,
    playng_game,
)

pygame.init()

#название игры
pygame.display.set_caption("Леталки!")

while cfg.new_game:
    initial_screen()
    playng_game()
    gameover_screen()

pygame.display.flip()
pygame.quit()

# TODO:
# Идеи для улучшения игры от Игоря:
# 1.

# Идеи для улучшения игры от Софы:
# 2. эффект полета пуль и метеоритов
# 3. 1 - при начале игры будет загрузка/реклама
# 4. звуки попадания в метеориты не совпадают

# что нужно запоминать чтобы возобновить игру после паузы и закрытия:
# счет. рекорд. жизни
# положение корабля, положение пуль, положение метеоритов


# Далекие планы - сохранение в файл. окно настроек. возможность поставить на полный экран


# начнем делать механизм восстановления игры после паузы и закрытия
