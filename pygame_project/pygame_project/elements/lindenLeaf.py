from elements.leaf import Leaf
import math
import pygame

class LindenLeaf(Leaf):
    """
    Класс липового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/linden.png')

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        self.rect.y += self.vy
        self.rect.x += math.cos(pygame.time.get_ticks() * 0.0001) * 2
        self.angle = 0
        self.rotate_sprite()
        self.check_collision()