import tkinter as tk
from tkinter import Listbox
import os
import library
import player

MUSIC_FOLDER = r"C:\Users\iliam\Music"  # ← change this to your folder

root = tk.Tk()
root.title("Music Player")
root.geometry("400x300")

songs = library.get_songs(MUSIC_FOLDER)

listbox = Listbox(root, width=50, height=10)
listbox.pack(pady=10)

for song in songs:
    listbox.insert(tk.END, song)

def play_selected():
    selected = listbox.curselection()
    if selected:
        song_name = listbox.get(selected[0])
        song_path = os.path.join(MUSIC_FOLDER, song_name)
        player.play(song_path)

tk.Button(root, text="Play", command=play_selected).pack(pady=5)
tk.Button(root, text="Pause", command=player.pause).pack(pady=5)
tk.Button(root, text="Stop", command=player.stop).pack(pady=5)

root.mainloop()
