from elements.leaf import Leaf
import random
import math
import pygame

class MapleLeaf(Leaf):
    """
    Класс кленового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/maple.png', (100, 120), (100, 120))
        self.reset()
        self.vy = random.uniform(0.3, 0.8)
        self.sway_frequency = random.uniform(0.001, 0.003)

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        t = pygame.time.get_ticks() * self.sway_frequency
        self.rect.y += self.vy
        glide_x = math.sin(t) * 10
        self.rect.x += glide_x
        self.angle = glide_x * -4
        self.rotate_sprite()
        self.check_collision()