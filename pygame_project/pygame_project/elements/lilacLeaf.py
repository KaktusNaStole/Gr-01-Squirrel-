from elements.leaf import Leaf
import random
import math
import pygame

class LilacLeaf(Leaf):
    """
    Класс сиреневого листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/lilac.png')

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        t = pygame.time.get_ticks() * 0.005
        self.rect.y += self.vy
        self.rect.x += math.sin(t) * 2
        if random.random() > 0.9: self.angle += random.randint(-5, 5)
        self.rotate_sprite()
        self.check_collision()