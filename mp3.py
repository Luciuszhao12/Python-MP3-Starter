import pygame

pygame.init()
pygame.mixer.music.load("LARVA.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

from PIL import Image
im = Image.open("images.jpg")
im.show()