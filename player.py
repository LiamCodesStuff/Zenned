import pygame
pygame.mixer.init()

def play(song_path):
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()

def pause():
    pygame.mixer.music.pause()

def unpause():
    pygame.mixer.music.unpause()

def stop():
    pygame.mixer.music.stop()

def set_volume(level):
    pygame.mixer.music.set_volume(level)    
