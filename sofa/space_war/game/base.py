import pygame
import random

from configuration import config as cfg
from .space_ship import Spaceship
from .meteorit import Meteorit
from .header import Header
from .record import load_count, save, load_score, load_meteorits, load_bullets
from .button import Button
from .settings import settings_menu


#пока показывает основную игру
def playng_game():
    # координата заднего фона, будет меняться по мере его движения
    bg_x = 0
    # подгружаем очки из info.json при старте
    if cfg.load_saved_game:
        cfg.score = load_score()
        cfg.meteorits = [Meteorit(**m) for m in load_meteorits()]
        cfg.bullets = load_bullets()
    else:
        cfg.score = 0
        cfg.meteorits = []
        cfg.bullets = []

    # создаем экземпляры классов
    ship = Spaceship()
    # создать список нажатых клавиш
    pressed = set()
    # создаем экземпляр класса Header
    header = Header()
    button_save = Button("Сохранение игры", cfg.HEIGHT // 2 + 60, 300)
    button_continue = Button("Продолжить", cfg.HEIGHT // 2 + 80, 300)
    button_settings = Button("Настр.", 10, cfg.WIDTH // 2)

    while cfg.running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save(spaceship_x=ship.x, spaceship_y=ship.y)
                cfg.running = False
                cfg.new_game = False
                
            if event.type == pygame.KEYDOWN:
                pressed.add(event.scancode)
                # если кнопка e нажата и нет паузы
                if event.scancode == pygame.KSCAN_E and not cfg.paused:
                    #выпуск пули
                    cfg.bullets.append(ship.shoot())
                    cfg.sound_loader["shoot_sound"].play()
                    
                    
            if cfg.paused and button_save.is_clicked(event):
                save(
                    lives=ship.lives,
                    score=cfg.score,
                    spaceship_x=ship.x,
                    spaceship_y=ship.y,
                    meteorits=[m.to_dict() for m in cfg.meteorits],
                    bullets=cfg.bullets
                    )
                
            if not cfg.paused and button_settings.is_clicked(event):
                pygame.mixer.music.stop
                cfg.setting = True
                settings_menu()
                pygame.mixer.music.play
            
            if button_continue.is_clicked(event):
                cfg.setting = True
                cfg.running = False
                pygame.mixer.music.stop
                settings_menu()
                pygame.mixer.music.play
                    
            if event.type == pygame.KEYUP:
                pressed.discard(event.scancode)
                
            if button_continue.is_clicked(event):
                pygame.mixer.music.unpause()
                cfg.paused = not cfg.paused

            if event.type == pygame.KEYDOWN:
                #если нажат таб
                if event.scancode == pygame.KSCAN_TAB or button_continue.is_clicked(event):
                    # если игра на паузе
                    if cfg.paused:
                        #музыка без паузы
                        settings_menu()
                    else:
                        pygame.mixer.music.pause()
                        save(spaceship_y=ship.y, spaceship_x=ship.x)
                    cfg.paused = not cfg.paused
                if event.scancode == pygame.KSCAN_C:
                    cfg.music = not cfg.music
                    if not cfg.paused:
                        if cfg.music:
                            pygame.mixer.music.unpause()
                        else:
                            pygame.mixer.music.pause()
                    
        if not cfg.paused:
            # сдвигаем наш фон влево
            bg_x -= cfg.background_speed
            if bg_x <= -cfg.bg_width:
                bg_x = 0
            
            ship.move(pressed)

            # Логика метеоритов
            cfg.spawn_timer += 1

            if cfg.spawn_timer >= cfg.spawn_interval:
                cfg.spawn_timer = 0
                cfg.meteorits.append(Meteorit())


            for meteorit in cfg.meteorits:
                meteorit.move()

            for bullet in cfg.bullets:
                bullet["x"] += cfg.bullet_speed
                
            cfg.bullets = [b for b in cfg.bullets if b["x"] < cfg.WIDTH]
            
            spaceship_rect = ship.rect

            remaining_meteorits = []

            for meteorit in cfg.meteorits:
                #столкновение
                hit = False

                if spaceship_rect.colliderect(meteorit.rect):
                    cfg.sound_loader["munis_lives_sound"].play()
                    hit = True
                    alive = ship.minus_lives()
                    cfg.running = alive
                    cfg.showing_game_over = not alive

                for bullet in cfg.bullets:
                    bullet_rect = pygame.Rect(bullet["x"] - cfg.bullet_radius // 2, bullet["y"] - cfg.bullet_radius // 2, cfg.bullet_radius, cfg.bullet_radius)

                    if bullet_rect.colliderect(meteorit.rect):
                        cfg.sound_loader["bang_sound"].play()
                        hit = True
                        cfg.score += 1
                        save(score=cfg.score)
                        if bullet in cfg.bullets:
                            cfg.bullets.remove(bullet)
                        break
                    
                if not hit:
                    remaining_meteorits.append(meteorit)

            cfg.meteorits = remaining_meteorits

        cfg.screen.blit(cfg.background_image, (bg_x, 0))
        cfg.screen.blit(cfg.background_image, (bg_x + cfg.bg_width, 0))

        #вывод метеоритов
        for meteorit in cfg.meteorits:
            meteorit.draw()
            
        #вывод пуль
        for bullet in cfg.bullets:
            cfg.screen.blit(cfg.bullet_image, (bullet["x"] - cfg.bullet_radius // 2, bullet["y"] - cfg.bullet_radius // 2))
        
        ship.draw()
        
        header.draw(ship.lives, cfg.score)

        button_settings.draw([0, 55, 87])

        #пауза
        if cfg.paused:
            #текст
            paused_text = cfg.font.render("Пауза!", True, (255, 255, 255))
            control_text = cfg.font.render("WS - управление, E - выстрел", True, (255, 255, 255))
            control_text2 = cfg.font.render("TAB - пауза/продолжить, C - включить/выключить музыку", True, (255, 255, 255))

            #расположение текста
            pause_rect = paused_text.get_rect(center = (cfg.WIDTH // 2, cfg.HEIGHT // 2 - 40))
            control_rect = control_text.get_rect(center = (cfg.WIDTH // 2, cfg.HEIGHT // 2 + 110))
            control_rect2 = control_text2.get_rect(center = (cfg.WIDTH // 2, cfg.HEIGHT // + 140))

            #вывод текста
            cfg.screen.blit(paused_text, pause_rect)
            cfg.screen.blit(control_text, control_rect)
            cfg.screen.blit(control_text2, control_rect2)
            
            button_save.draw([0, 55, 87])
            button_continue.draw([0, 55, 87])

    

        
        pygame.display.flip()

        #фпс
        cfg.clock.tick(60)


 #rect круг, draw отрисовка, move движение,  spawn появление