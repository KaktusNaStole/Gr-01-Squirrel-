from elements.leaf import Leaf
import random
import pygame

class OakLeaf(Leaf):
    """
    Класс дубового листа.
    """
    def __init__(self):
        super().__init__()
        self.load_and_scale_image('assets/oak.png')
        self.reset()
        self.vy = random.uniform(1.5, 2.5)
        self.rot_speed = 0

    def update(self):
        """
        Обновляет координаты и угол поворота листа для текущего кадра.
        """
        self.rect.y += self.vy
        t_pos = pygame.time.get_ticks() * 0.0005
        curve_move = t_pos ** 1.1
        if (pygame.time.get_ticks() // 5000) % 2 == 0: self.rect.x += curve_move
        else: self.rect.x -= curve_move
        self.angle = curve_move * 1.5
        self.rotate_sprite()
        self.check_collision()