from elements.leaf import Leaf
import math
import random
import pygame

class AppleLeaf(Leaf):
    """
    Класс яблоневого листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/apple.png')
        self.rot_speed = random.uniform(-2, 2)
        self.sway_amplitude = random.uniform(20, 50)
        self.sway_offset = random.uniform(0, math.pi * 2)

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        t = pygame.time.get_ticks() * 0.002
        self.rect.y += self.vy
        self.vx = math.cos(t + self.sway_offset) * self.sway_amplitude * 0.01
        self.rect.x += self.vx
        self.rotate_sprite()
        self.check_collision()