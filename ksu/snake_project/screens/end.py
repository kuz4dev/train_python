import pygame
from game.record import save, load_record
from game import config as cfg
from game import Button
from game import reset_game

new_start_button = Button((187, 504), 35)
exit_button = Button((813, 504), 35)

def show_end(screen, pause_font, clock):
    if not cfg.game_over:
        return
    
    # проверяем и записываем новый рекорд, если он есть
    read_record = load_record()
    print(f"Предыдущий рекорд: {read_record}")
    
    if cfg.score > read_record:
        save(record=cfg.score)
        
    save(
        score = 0,
        snake_direction = "RIGHT",
        current_boost = [],
        current_food = [],
        current_obstacles = [], 
        snake_position = [100, 160],
        snake_body = [[100, 100], [80, 100]]
    )

    while cfg.game_over:

        screen.blit(cfg.bedroom_background, cfg.bedroom_rect)
        screen.blit(cfg.console_image, cfg.console_rect)
        new_start_button.draw(screen)
        exit_button.draw(screen)

        go_show_score = pause_font.render(f"Игра закончена! Ваш счет: {cfg.score}", True, (176,176,176))
        go_score_rect = go_show_score.get_rect(center = (cfg.WIDTH // 2, (cfg.HEIGHT // 2) - 30))
        screen.blit(go_show_score, go_score_rect)

        exit_go_text = pause_font.render("Нажмите X для выхода", True, (176,176,176))
        go_exit_rect = exit_go_text.get_rect(center = (cfg.WIDTH // 2, (cfg.HEIGHT // 2) - 5))
        screen.blit(exit_go_text, go_exit_rect)

        record_text = pause_font.render(f"Рекорд: {load_record()}", True, (176,176,176))
        record_rect = record_text.get_rect(center = (cfg.WIDTH // 2, (cfg.HEIGHT // 2) + 30))
        screen.blit(record_text, record_rect)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.scancode == pygame.KSCAN_X:
                    cfg.game_over = False

            if new_start_button.is_clicked(event):
                # какие действия
                # начать новую игру
                reset_game()
                cfg.game_over = False
                cfg.running = True

            if exit_button.is_clicked(event) or event.type == pygame.QUIT:
                cfg.game_over = False
                cfg.is_open = False

                

        pygame.display.flip()
            
        clock.tick(60)