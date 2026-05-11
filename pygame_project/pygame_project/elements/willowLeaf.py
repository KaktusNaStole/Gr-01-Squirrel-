from elements.leaf import Leaf
import random
import math
import pygame

class WillowLeaf(Leaf):
    """
    Класс ивового листа.
    """
    def __init__(self):
        self.width_hint = random.randint(15, 25)
        self.height_hint = random.randint(70, 100)
        super().__init__()
        self.load_and_scale_image('assets/willow.png')
        self.reset()
        self.vy = random.uniform(1, 2)

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        t = pygame.time.get_ticks() * 0.001
        self.rect.y += self.vy
        self.rect.x += math.cos(self.rect.y * 0.02) * 5
        self.angle = math.sin(t) * 30
        self.rotate_sprite()
        self.check_collision()