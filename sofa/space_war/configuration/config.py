import os
import pygame

pygame.init()

clock = pygame.time.Clock()

# Папка, где лежит сам скрипт
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Папка с ассетами
ASSETS_DIR = os.path.join(BASE_DIR, "..", "assets")
# Путь к записям информации о игре
RECORD_DIR = os.path.join(BASE_DIR, "..", "records", "info.json")

#ширина окна
WIDTH = 800
#высота окна
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

# размер изображений жизней и очков
header_image_size = 55
# отступ от края экрана для жизней и очков
header_indent = 15

#ширина кнопки
button_width = 200
#высота кнопки
button_height = 50
#положение кнопки (по центру экрана)
button_x = WIDTH // 2 - button_width // 2
button_y = HEIGHT // 2 - button_height // 2

#широта корабля
spaceship_width = 110
#высота корабля
spaceship_height = 100
#широта положения корабля
spaceship_x = WIDTH - 790
#высота положения корабля
spaceship_y = HEIGHT - spaceship_height - 30
#скорость корабля
spaceship_speed = 8


#широта метеорита
meteorit_x = WIDTH - 30
#высота метеорита
meteorit_y = HEIGHT
#радиус метеорита
meteorit_radius = 60


#радиус снаряда
bullet_radius = 25
#скорость снаряда
bullet_speed = 7

bullet_x = 0
bullet_y = 0

bullets = []
meteorits = []
spawn_timer = 0
# Интервал между появлением метеоритов в миллисекундах
spawn_interval = 80  

#cчет
score = 0
#жизни
lives = 3

paused = False
music = True
running = False
initial_window = True
showing_game_over = False
load_saved_game = False
new_game = True
setting = False

background_speed = 4

#шрифты
font = pygame.font.Font(os.path.join(ASSETS_DIR, "pixelmplusbold.ttf"), 16)
game_over = pygame.font.Font(os.path.join(ASSETS_DIR, "pixelmplusbold.ttf"), 25)

#начальный задний фон
start_background_image = pygame.image.load(os.path.join(ASSETS_DIR, "start_background.jpg")).convert()
start_background_image = pygame.transform.scale(start_background_image, (WIDTH, HEIGHT))

# подгрузка заднего фона игры
background_image = pygame.image.load(os.path.join(ASSETS_DIR, "background.jpg")).convert()
bg_ratio = HEIGHT / background_image.get_height()
bg_width = int(background_image.get_width() * bg_ratio)
background_image = pygame.transform.scale(background_image, (bg_width, HEIGHT))

# подгрузка заднего фона настроек
setting_image = pygame.image.load(os.path.join(ASSETS_DIR, "background_settings.jpg")).convert()
setting_ratio = HEIGHT / setting_image.get_height()
setting_width = int(setting_image.get_width() * setting_ratio)
setting_image = pygame.transform.scale(setting_image, (setting_width, HEIGHT))

#конечный задний фон
over_background_image = pygame.image.load(os.path.join(ASSETS_DIR, "over_background.jpg")).convert()
over_background_image = pygame.transform.scale(over_background_image, (WIDTH, HEIGHT))

#корабль
spaceship_image = pygame.image.load(os.path.join(ASSETS_DIR, "spaceship.png")).convert_alpha()
spaceship_image = pygame.transform.scale(spaceship_image, (spaceship_width, spaceship_height))

#метеорит
meteorit_image = pygame.image.load(os.path.join(ASSETS_DIR, "meteorit.png")).convert_alpha()
meteorit_image = pygame.transform.scale(meteorit_image, (meteorit_radius, meteorit_radius))

#пуля
bullet_image = pygame.image.load(os.path.join(ASSETS_DIR, "bullet.png")).convert_alpha()
bullet_image = pygame.transform.scale(bullet_image, (bullet_radius, bullet_radius))

music_loader = {
    "main_track": os.path.join(ASSETS_DIR, "main_track.mp3"),
    "over_track": os.path.join(ASSETS_DIR, "over_track.mp3"),
    "start_track": os.path.join(ASSETS_DIR, "initial_song.mp3"),
}

sound_loader = {
    "shoot_sound": pygame.mixer.Sound(os.path.join(ASSETS_DIR, "shoot.mp3")),
    "munis_lives_sound": pygame.mixer.Sound(os.path.join(ASSETS_DIR, "minus_lives.mp3")),
    "bang_sound": pygame.mixer.Sound(os.path.join(ASSETS_DIR, "bam.mp3")),
}

for sound in sound_loader.values():
    sound.set_volume(0.1)
