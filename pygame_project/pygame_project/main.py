import pygame
import sys
import os
from elements.appleLeaf import AppleLeaf
from elements.aspenLeaf import AspenLeaf
from elements.birchLeaf import BirchLeaf
from elements.ashLeaf import AshLeaf
from elements.mapleLeaf import MapleLeaf
from elements.oakLeaf import OakLeaf
from elements.plumLeaf import PlumLeaf
from elements.willowLeaf import WillowLeaf
from elements.lilacLeaf import LilacLeaf
from elements.lindenLeaf import LindenLeaf

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60
PHOTO_PATH = 'photo.jpg'

def main():
    """
    Главная функция для инициализации Pygame, настройки экрана,
    загрузки ресурсов и запуска основного цикла анимации.
    """
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Falling Leaves Animation")
    clock = pygame.time.Clock()
    if os.path.exists(PHOTO_PATH):
        try:
            bg = pygame.image.load(PHOTO_PATH).convert()
            bg = pygame.transform.scale(bg, (WINDOW_WIDTH, WINDOW_HEIGHT))
        except pygame.error as e:
            print(f"Error loading photo: {e}")
    else:
        print("Photo not found") # Если фото не найдено, используем однотонный фон
        bg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        bg.fill((40, 44, 52))
    all_sprites = pygame.sprite.Group()
    leaf_classes = [AppleLeaf, AspenLeaf, BirchLeaf, AshLeaf, MapleLeaf, OakLeaf, PlumLeaf, WillowLeaf, LilacLeaf, LindenLeaf]
    for leaf in leaf_classes:
        all_sprites.add(leaf())
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        all_sprites.update()
        screen.blit(bg, (0, 0))
        all_sprites.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()