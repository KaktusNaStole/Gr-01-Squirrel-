from elements.leaf import Leaf
import random

class PlumLeaf(Leaf):
    """
    Класс сливового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/plum.png')
        self.reset()
        self.vy += 0.5
        self.rot_speed = random.choice([-5, -4, -3, 3, 4, 5])

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        self.rect.y += self.vy
        self.rect.x += 0.5
        self.rotate_sprite()
        self.check_collision()