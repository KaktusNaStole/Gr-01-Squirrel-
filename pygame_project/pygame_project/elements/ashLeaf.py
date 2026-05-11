from elements.leaf import Leaf
import random

class AshLeaf(Leaf):
    """
    Класс рябинового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/ash.png')

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        self.rect.y += self.vy
        self.rect.x += random.randint(-5, 5)
        self.angle += random.randint(-25, 25)
        self.rotate_sprite()
        self.check_collision()