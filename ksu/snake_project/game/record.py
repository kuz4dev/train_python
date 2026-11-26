from game import config as cfg
import json

# 1 - функция загрузки всех данных из json файла
# 2 - функция сохранения всех данных в json файл

def load():
    try:
        with open(cfg.RECORD_DIR, "r", encoding='utf-8') as file:
            return json.load(file)
    except:
        return {"record": 0}
    
def load_record():
    return load().get("record", 0)

def load_score():
    return load().get("score", cfg.score)

# self.position = cfg.snake_position
#         self.body = cfg.snake_body
#         self.direction = "RIGHT"

def load_direction():
    return load().get("snake_direction", cfg.snake_direction)
    
def save(record = None, score = None, snake_position = None, snake_direction = None):
    data = load()
    
    if record is not None:
        data["record"] = record
        
    if score is not None:
        data["score"] = score
        
    with open(cfg.RECORD_DIR, "w", encoding='utf-8') as file:
        json.dump(data, file)
