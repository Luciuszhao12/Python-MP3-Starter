import pygame
from PIL import Image

x = input("What song would you like, wallahi, toi or larva: ")
if x == "wallahi":
    im = Image.open("maxresdefault.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("WALLAHI.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

if x == "toi":
    im = Image.open("artworks-W9kRou4gNK3daCEW-S4eawg-t500x500.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("TOI.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

if x == "larva":
    im = Image.open("images.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("LARVA.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)