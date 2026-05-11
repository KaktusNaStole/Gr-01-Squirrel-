from elements.leaf import Leaf
import random
import math
import pygame

class AspenLeaf(Leaf):
    """
    Класс осинового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/aspen.png', (50, 70), (50, 70))
        self.reset()
        self.vy = random.uniform(2, 4)

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        t_slow = (pygame.time.get_ticks() + self.time_offset) * 0.001
        t_fast = (pygame.time.get_ticks() + self.time_offset) * 0.03
        self.rect.y += self.vy
        self.rect.x += math.cos(t_slow) * 1 + math.sin(t_fast) * 2
        self.angle = math.sin(t_fast) * 15
        self.rotate_sprite()
        self.check_collision()