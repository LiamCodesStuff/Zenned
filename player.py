import pygame
from mutagen.mp3 import MP3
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

def get_length(song_path):
    audio = MP3(song_path)
    return audio.info.length

def seek(song_path, seconds):
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play(start=seconds)

def get_pos():
    return pygame.mixer.music.get_pos() / 1000 
