import json
from configuration import config as cfg

# {"count": 14, "lives": 3}

def load():
    try:
        with open(cfg.RECORD_DIR, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return {"count": 0, "lives": cfg.lives}
    
def load_count():
    return load().get("count", 0)

def load_lives():
    return load().get("lives", cfg.lives)

def load_score():
    return load().get("score", cfg.score)

def load_spaceship_coordinates():
    data = load()
    return (data.get("spaceship_x", cfg.spaceship_x), data.get("spaceship_y", cfg.spaceship_y))

def load_meteorits():
    return load().get("meteorits", [])

def load_bullets():
    return load().get("bullets", [])

def save(score = None, lives = None, count = None, spaceship_x = None, spaceship_y = None, meteorits = None, bullets = None):
    # подгружать наши данные из файла
    data = load()
    # мы проверяем в условии есть ли нужные поля
    if count is not None:
        data["count"] = count
        
    if lives is not None:
        data["lives"] = lives
        
    if score is not None:
        data["score"] = score

    if spaceship_x is not None:
        data["spaceship_x"] = spaceship_x

    if spaceship_y is not None:
        data["spaceship_y"] = spaceship_y
        
    if meteorits is not None:
        data["meteorits"] = meteorits

    if bullets is not None:
        data["bullets"] = bullets

    with open(cfg.RECORD_DIR, "w", encoding="utf-8") as file:
        json.dump(data, file)
        
        
# у нас есть две разные сущности - рекорд и количество очков
# нам нужно отдельно хранить наш рекорд и отдельно хранить количество метеоритов сбитых в текущей игре
