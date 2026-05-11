import pygame
import random
import os

WIDTH, HEIGHT = 800, 600
COLORS = [(255, 165, 0), (255, 215, 0), (255, 140, 0), (154, 205, 50), (250, 128, 114)]

class Leaf(pygame.sprite.Sprite):
    """
    Базовый класс, представляющий падающий лист в анимации.
    Обеспечивает общую логику загрузки, вращения и проверки границ.
    """
    def __init__(self):
        super().__init__()
        self.image_orig = None
        self.width_hint = random.randint(30, 60)
        self.height_hint = random.randint(40, 80)
        # Если изображение не найдено, создаем простой эллипс для листа
        self.image_orig = pygame.Surface((self.width_hint, self.height_hint), pygame.SRCALPHA)
        pygame.draw.ellipse(self.image_orig, random.choice(COLORS), (0, 0, self.width_hint, self.height_hint))
        self.image = self.image_orig.copy()
        self.rect = self.image.get_rect()
        self.angle = 0
        self.rot_speed = 0
        self.time_offset = random.uniform(0, 10000)
        self.reset(initial_spawn=True)

    def load_and_scale_image(self, path, width_range = (50, 70), height_range = (50, 70)):
        """
        Загружает изображение листа из файла и масштабирует его в заданных пределах.
        
        :param path: Путь к файлу изображения.
        :param width_range: Кортеж (min, max) для случайной генерации ширины.
        :param height_range: Кортеж (min, max) для случайной генерации высоты.
        """
        if os.path.exists(path):
            try:
                img = pygame.image.load(path).convert_alpha()
                w = random.randint(*width_range)
                h = random.randint(*height_range)
                self.image_orig = pygame.transform.smoothscale(img, (w, h))
                self.image = self.image_orig.copy()
                self.rect = self.image.get_rect()
            except pygame.error as e:
                print(f"Error loading image: {e}")
        else:
            print("Image not found")

    def reset(self, initial_spawn=False):
        """
        Сбрасывает позицию листа, перемещая его за верхнюю границу экрана.
        
        :param initial_spawn: Флаг для более широкого разброса высоты при первом появлении.
        """
        if initial_spawn:
            self.rect.y = random.randint(-1500, -50)
        else:
            self.rect.y = random.randint(-200, -50)
        self.rect.x = random.randint(-50, WIDTH + 50)
        self.vy = random.uniform(0.5, 2.5)
        self.vx = 0

    def rotate_sprite(self):
        """
        Вращает спрайт на заданную величину угла (self.rot_speed) 
        вокруг его центра, предотвращая искажение размеров.
        """
        if self.rot_speed == 0:
            return
        self.angle = (self.angle + self.rot_speed) % 360
        old_center = self.rect.center
        self.image = pygame.transform.rotate(self.image_orig, self.angle)
        self.rect = self.image.get_rect(center=old_center)

    def check_collision(self):
        """
        Проверяет выход листа за границы экрана. 
        Если лист исчез из виду, он возвращается наверх (reset).
        """
        if self.rect.top > HEIGHT or self.rect.bottom < -50 or self.rect.right < -50 or self.rect.left > WIDTH + 50:
            self.reset()