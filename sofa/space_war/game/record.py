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


def save(score = None, lives = None, count = None):
    # подгружать наши данные из файла
    data = load()
    # мы проверяем в условии есть ли нужные поля
    if count is not None:
        data["count"] = count
        
    if lives is not None:
        data["lives"] = lives
        
    if score is not None:
        data["score"] = score

    with open(cfg.RECORD_DIR, "w", encoding="utf-8") as file:
        json.dump(data, file)
        
        
# у нас есть две разные сущности - рекорд и количество очков
# нам нужно отдельно хранить наш рекорд и отдельно хранить количество метеоритов сбитых в текущей игре
