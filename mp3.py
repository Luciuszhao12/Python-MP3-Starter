import pygame
from PIL import Image


def music1():
        from PIL import Image
        im = Image.open("maxresdefault.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("WALLAHI.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music2():
        from PIL import Image
        im = Image.open("artworks-W9kRou4gNK3daCEW-S4eawg-t500x500.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("TOI.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music3():
        from PIL import Image
        im = Image.open("images.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("LARVA.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music4():
        from PIL import Image
        im = Image.open("artworks-ADD9DVrTTEtteRxs-3wQ1IQ-t1080x1080.jpg")
        im.show()
        
        
        pygame.init()
        pygame.mixer.music.load("Jonkler- Why So Serious (AGRESSIVE JOKER PHONK REMIX).mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music5():
        from PIL import Image
        im = Image.open("mqdefault.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("Skibidi Toilet (AGRESSIVE GAMING PHONK REMIX).mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break


import tkinter as tk

window = tk.Tk()
window.geometry("400x200")

button1 = tk.Button(window, text="Say Wallahi Bro", command=music1)
button1.pack(side="left")
button2 = tk.Button(window, text="Thick of It", command=music2)
button2.pack(side="left")
button3 = tk.Button(window, text="Larva", command=music3)
button3.pack(side="left")
button4 = tk.Button(window, text="Why So Serious", command=music4)
button4.pack(side="left")
button5 = tk.Button(window, text="Skibidi Toilet", command=music5)
button5.pack(side="left")
window.mainloop()