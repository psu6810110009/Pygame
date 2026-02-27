#entity.py
class Entity:
    def __init__(self, sprite = None):
        self.sprite = None
    def draw(self, surface, pos):
        x, y = pos
        if self.sprite != None:
            pass
        