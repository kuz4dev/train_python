from game import config as cfg
import json

# 1 - функция загрузки всех данных из json файла
# 2 - функция сохранения всех данных в json файл

def load():
    try:
        with open(cfg.RECORD_DIR, "r", encoding='utf-8') as file:
            return json.load(file)
    except:
        return {
            "record": 0,
            "score": 0,
            "snake_position": [100, 160],
            "snake_body": [[100, 100], [80, 100]],
            "snake_direction": "RIGHT",
            "current_obstacles": [],
            "current_boost": [],
            "current_food": []
        }
    
def load_record():
    return load().get("record", 0)

def load_score():
    return load().get("score", cfg.score)

def load_direction():
    return load().get("snake_direction", "RIGHT")

def load_boost():
    return load().get("current_boost", [])

def load_food():
    return load().get("current_food", [])

def load_obstacles():
    return load().get("current_obstacles", [])

def load_snake_position():
    return load().get("snake_position", [100, 160])

def load_snake_body():
    return load().get("snake_body", [[100, 100], [80, 100]])


    
def save(record = None, score = None, snake_direction = None, current_boost = None, current_food = None, current_obstacles = None, 
         snake_position = None, snake_body = None):
    data = load()
    
    if record is not None:
        data["record"] = record
        
    if score is not None:
        data["score"] = score

    if snake_direction is not None:
        data["snake_direction"] = snake_direction

    if current_boost is not None:
        data["current_boost"] = current_boost

    if current_food is not None:
        data["current_food"] = current_food

    if current_obstacles is not None:
        data["current_obstacles"] = current_obstacles

    if snake_position is not None:
        data["snake_position"] = snake_position

    if snake_body is not None:
        data["snake_body"] = snake_body
        
    with open(cfg.RECORD_DIR, "w", encoding='utf-8') as file:
        json.dump(data, file)
