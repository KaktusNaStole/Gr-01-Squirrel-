from elements.leaf import Leaf
import random

class BirchLeaf(Leaf):
    """
    Класс березового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/birch.png')
        self.width_hint = random.randint(25, 35)
        self.height_hint = random.randint(30, 45)
        self.reset()
        self.vy += 0.2
        self.vx_base = random.choice([-1, 1])

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        self.rect.y += self.vy
        if random.random() > 0.95: self.vx_base *= -1
        self.rect.x += self.vx_base * random.uniform(0.5, 2.0)
        self.angle += random.randint(-10, 10)
        self.rotate_sprite()
        self.check_collision()