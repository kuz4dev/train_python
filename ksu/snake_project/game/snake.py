from game import config as cfg
import pygame
from game.record import save, load_direction, load_snake_position, load_snake_body

class Snake:
    def __init__(self):
        self.position = load_snake_position()
        self.body = load_snake_body()
        self.direction = load_direction()
        self.head_color = pygame.Color(213,149,239)
        self.body_center_color = pygame.Color(241,246,147)
        self.tail_color = pygame.Color(110,235,237)

    def set_position(self, new_position):
        self.position = new_position
        
    # меняем направление движения змейки
    def change_direction(self, new_direction):
        opposite_directions = {
            'UP': 'DOWN',
            'DOWN': 'UP',
            'LEFT': 'RIGHT',
            'RIGHT': 'LEFT'
        }
        
        if new_direction != opposite_directions[self.direction]:
            self.direction = new_direction
            
        # save(snake_direction=self.direction)

    # добавление новой части тела змейки и удаление хвоста, если змейка не ест
    def update_body(self):
        self.body.insert(0, list(self.position))
        
        ate = False

        #проверка на столкновение с едой
        for food in cfg.current_food:
            if food[:2] == self.position:
                cfg.sft_eat.play()
                cfg.current_food.remove(food)
                ate = True
                cfg.score += 5000
                break
        
        #удаление хвоста
        if not ate:
            self.body.pop()

    # проверка столкновений с границами и самим собой True - столкновение, False - нет
    def check_collision_border(self):
        return (self.position[0] == cfg.FIELD_RIGHT - cfg.BLOCK and 
            self.direction == "RIGHT") or (self.position[0] == cfg.FIELD_LEFT and 
            self.direction == "LEFT") or (self.position[1] == cfg.FIELD_UP and 
            self.direction == "UP") or (self.position[1] == cfg.FIELD_DOWN - cfg.BLOCK and 
            self.direction == "DOWN")
            
    def self_collision(self):
        return self.position in self.body[1:]
    
    
    def _get_color(self, index, length):
        t = index / max(length - 1, 10)
        if t < 0.5:
            return self.head_color.lerp(self.body_center_color, t * 2)
        else:
            return self.body_center_color.lerp(self.tail_color, (t - 0.5) * 2)
        
    def get_average_color(self):
        snake_len = len(self.body)
        colors = [self._get_color(index, snake_len) for index in range(snake_len)]
        
        red = sum(color.r for color in colors) // snake_len
        green = sum(color.g for color in colors) // snake_len
        blue = sum(color.b for color in colors) // snake_len
        
        return (red, green, blue)
    

    def draw_body(self, screen):
        length = len(self.body)
        
        for i, one in enumerate(self.body):
            color = self._get_color(i, length)
            pygame.draw.rect(screen, color, pygame.Rect(one[0], one[1], cfg.BLOCK, cfg.BLOCK))

    def get_boost(self):
        # врезание в змейку и ускорение-возвращение
        for boost in cfg.current_boost:
            if boost == self.position:
                cfg.sft_buff.play()
                cfg.current_boost.remove(boost)
                cfg.speed += cfg.SPEED_BOOST

                cfg.boost_end_time = pygame.time.get_ticks() + 10000
                break
    
    def get_next_position(self):
        # следующая позиция змейки
        if self.direction == 'UP':
            next_pos = [self.position[0], self.position[1] - cfg.BLOCK]
        elif self.direction == 'DOWN':
            next_pos = [self.position[0], self.position[1] + cfg.BLOCK]
        elif self.direction == 'LEFT':
            next_pos = [self.position[0] - cfg.BLOCK, self.position[1]]
        elif self.direction == 'RIGHT':
            next_pos = [self.position[0] + cfg.BLOCK, self.position[1]]
    
        return next_pos