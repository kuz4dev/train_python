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
# Далекие планы - окно настроек. возможность поставить на полный экран.
# настройки и пауза кнопка с картинкой

# 1. эффект полета пуль и метеоритов
# 2. звуки попадания в метеориты не совпадают