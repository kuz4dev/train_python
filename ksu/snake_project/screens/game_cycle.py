from game import config as cfg
import pygame
from game import (
    get_obstacle,
    get_food,
    boost_spawn,
    draw_grid,
    Snake,
    draw_text_with_outline,
)
import random
from game.record import save, load_score, load_boost, load_obstacles, load_food

# создать список нажатых клавиш
pressed = set()

def game_cycle(screen, score_font, pause_font, clock, food_event, boost_event, obstacle_event):
    
    cfg.score = load_score()
    cfg.current_boost = load_boost()
    cfg.current_obstacles = load_obstacles()
    cfg.current_food = [[food[0], food[1], random.choice(cfg.food_image)] for food in load_food()]
    
    snake = Snake()
    
    pygame.time.set_timer(food_event, 2500)
    pygame.time.set_timer(boost_event, 45000)
    pygame.time.set_timer(obstacle_event, 25000)
    
    pygame.event.clear([food_event, boost_event, obstacle_event])  # очистка очереди событий перед началом игры

    cfg.load_sound()
    
    cfg.sft_buff.set_volume(0)
    cfg.sft_collision.set_volume(0)
    cfg.sft_eat.set_volume(0)
    cfg.paused_soundtrack.set_volume(0)

    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0)

    while cfg.running:

        next_pos = snake.get_next_position()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save(
                    score = cfg.score,
                    snake_direction = snake.direction,
                    current_boost = cfg.current_boost,
                    current_food = [[food[0], food[1]] for food in cfg.current_food],
                    current_obstacles = cfg.current_obstacles, 
                    snake_position = snake.position, 
                    snake_body = snake.body
                )
                cfg.running = False
                cfg.is_open = False

            if event.type == food_event and not cfg.paused:
                get_food(next_pos) 

            if event.type == boost_event and not cfg.paused:
                boost_spawn(next_pos)

            if event.type == obstacle_event and not cfg.paused:
                get_obstacle(next_pos)
                cfg.obstacle_lifetime = pygame.time.get_ticks() + 20000

            if event.type == pygame.KEYDOWN:

                pressed.add(event.scancode)

                if event.scancode == pygame.KSCAN_ESCAPE:
                    cfg.paused = not cfg.paused

                    if cfg.paused:
                        pygame.mixer.music.pause()
                        cfg.paused_soundtrack.play(-1)
                        save(
                            score = cfg.score,
                            snake_direction = snake.direction,
                            current_boost = cfg.current_boost,
                            current_food = [[food[0], food[1]] for food in cfg.current_food],
                            current_obstacles = cfg.current_obstacles, 
                            snake_position = snake.position, 
                            snake_body = snake.body
                        )
                    else:
                        pygame.mixer.music.unpause()
                        cfg.paused_soundtrack.stop()
    
                if not cfg.paused:

                    # изменение направления змейки
                    if event.scancode == pygame.KSCAN_W:
                        snake.change_direction('UP')
                    elif event.scancode == pygame.KSCAN_S:
                        snake.change_direction('DOWN')
                    elif event.scancode == pygame.KSCAN_A:
                        snake.change_direction('LEFT')
                    elif event.scancode == pygame.KSCAN_D:
                        snake.change_direction('RIGHT')

            if event.type == pygame.KEYUP:
                pressed.discard(event.scancode) 

        if not cfg.paused:

            # движение
            if snake.direction == 'UP':
                snake.set_position([snake.position[0], snake.position[1] - cfg.BLOCK])

            elif snake.direction == 'DOWN':
                snake.set_position([snake.position[0], snake.position[1] + cfg.BLOCK])

            elif snake.direction == 'LEFT':
                snake.set_position([snake.position[0] - cfg.BLOCK, snake.position[1]])

            elif snake.direction == 'RIGHT':
                snake.set_position([snake.position[0] + cfg.BLOCK, snake.position[1]])

            # выключение ускорения
            if cfg.boost_end_time and pygame.time.get_ticks() >= cfg.boost_end_time:
                cfg.speed -= cfg.SPEED_BOOST
                cfg.boost_end_time = 0

            # удаление препятствия для замены на новое
            if (cfg.obstacle_lifetime and pygame.time.get_ticks() >= cfg.obstacle_lifetime) and len(cfg.current_obstacles) == 6:
                print("функция заработала")
                cfg.current_obstacles.remove(random.choice(cfg.current_obstacles))
                cfg.obstacle_lifetime = 0

            screen.blit(cfg.snake_game_background, (0, 0))

            # сетка
            draw_grid(screen)


            draw_text_with_outline(screen, score_font, f"SCORE: {str(cfg.score).zfill(15)}", snake.get_average_color(), (cfg.WIDTH // 2, 50), outline_color=(255, 255, 255), thickness=1.5)
            # очки сверху экрана
            # ingame_score = score_font.render(f"SCORE: {str(cfg.score).zfill(15)}", True, snake.get_average_color())
            # ingame_score_rect = ingame_score.get_rect(center = (cfg.WIDTH // 2, 50))
            # screen.blit(ingame_score, ingame_score_rect)

            # постоянная перезапись головы и удаление хвоста для иллюзии движения
            snake.update_body()

            # рендер каждой части змеюки
            snake.draw_body(screen)

            #рендер еды
            for piece in cfg.current_food:
                screen.blit(piece[2], (piece[0], piece[1]))
                
            # буста
            for boost in cfg.current_boost:
                screen.blit(cfg.boost_image, (boost[0], boost[1]))

            # препятствий поблочно
            for obs in cfg.current_obstacles:
                for block in obs:
                    screen.blit(cfg.obstacle_image, (block[0], block[1]))

            # столкновение с препятствием поблочно
            for obs in cfg.current_obstacles:
                for block in obs:
                    if next_pos == block:
                        cfg.sft_collision.play()
                        cfg.game_over = True
                        cfg.running = False

            # проверка на столкновение с границами и врезание змейки в себя
            if snake.check_collision_border() or snake.self_collision():
                cfg.sft_collision.play()
                #sound

                # crash_time = pygame.USEREVENT +2
                # pygame.time.set_timer(crash_time, 2500)
                # if event.type == crash_time:
                
                cfg.game_over = True
                cfg.running = False

            # ускорение-возвращение
            snake.get_boost()
                
        # окно паузы
        if cfg.paused:
            # -text
            paused_text = pause_font.render("Пауза!", True, (82,87,91))
            pause_rect = paused_text.get_rect(center = (cfg.WIDTH // 2, cfg.HEIGHT // 2))
            screen.blit(paused_text, pause_rect)
        
        pygame.display.flip()

        clock.tick(cfg.speed)
        
    pygame.time.set_timer(food_event, 0)
    pygame.time.set_timer(boost_event, 0)
    pygame.time.set_timer(obstacle_event, 0)

    pygame.mixer.music.stop()
    cfg.paused_soundtrack.stop()