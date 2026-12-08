import tkinter as tk
from tkinter import Listbox
import os
import library
import player
import pygame

BG = "#0f0f0f"
CARD = "#1a1a1a"
FG = "#FFA500"
FG_DIM = "#FFA500"

root = tk.Tk()
root.title("Zenned")
root.geometry("500x550")
root.configure(bg=BG)

title = tk.Label(root, text="Zenned", font=("Segoe UI", 18, "bold"), bg=BG, fg=FG)
title.pack(pady=(15, 5))

subtitle = tk.Label(root, text="Good morning Liam!", font=("Segoe UI", 12), bg=BG, fg=FG_DIM)
subtitle.pack(pady=(0, 10))

MUSIC_FOLDER = "/home/liam/Music/MP3"
songs = library.get_songs(MUSIC_FOLDER)

listbox = Listbox(
    root, width=50, height=12,
    bg=CARD, fg=FG,
    selectbackground="#333333", selectforeground=FG,
    font=("Segoe UI", 10), relief="flat",
    highlightthickness=0, activestyle="none"
)
listbox.pack(pady=10, padx=20, fill="both", expand=True)

for song in songs:
    listbox.insert(tk.END, song)

# --- State ---
current_song_path = None
song_length = 0
is_seeking = False
is_paused = False

# --- Progress bar ---
progress = tk.Scale(
    root, from_=0, to=100, orient="horizontal", showvalue=0,
    bg=BG, fg=FG_DIM, troughcolor="#333333",
    highlightthickness=0, sliderrelief="flat"
)
progress.pack(fill="x", padx=40, pady=5)

ignore_updates = 0

def on_seek_start(event):
    global is_seeking
    is_seeking = True

def on_seek_end(event):
    global is_seeking, ignore_updates
    if current_song_path and song_length > 0:
        seek_time = progress.get()
        player.seek(current_song_path, seek_time)
        ignore_updates = 4  # skip a few updates so it doesn't snap back
    is_seeking = False

progress.bind("<ButtonPress-1>", on_seek_start)
progress.bind("<ButtonRelease-1>", on_seek_end)

def update_progress():
    global ignore_updates
    if ignore_updates > 0:
        ignore_updates -= 1
    elif not is_seeking and pygame.mixer.music.get_busy() and song_length > 0:
        current = player.get_pos()
        if current >= 0:
            progress.set(min(current, song_length))
    root.after(500, update_progress)
    
# --- Controls ---
def play_selected():
    global current_song_path, song_length, is_paused
    selected = listbox.curselection()
    if selected:
        song_name = listbox.get(selected[0])
        current_song_path = os.path.join(MUSIC_FOLDER, song_name)
        player.play(current_song_path)
        song_length = player.get_length(current_song_path)
        progress.config(to=max(song_length, 1))
        progress.set(0)
        is_paused = False
        pause_btn.config(text="Pause")

def toggle_pause():
    global is_paused
    if is_paused:
        player.unpause()
        is_paused = False
        pause_btn.config(text="Pause")
    else:
        player.pause()
        is_paused = True
        pause_btn.config(text="Unpause")

def stop_song():
    global is_paused, song_length
    player.stop()
    is_paused = False
    pause_btn.config(text="Pause")
    progress.set(0)
    song_length = 0

btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)

btn_style = {
    "bg": "#2a2a2a", "fg": FG,
    "activebackground": "#3a3a3a", "activeforeground": FG,
    "font": ("Segoe UI", 10), "relief": "flat",
    "width": 10, "cursor": "hand2", "bd": 0
}

tk.Button(btn_frame, text="Play", command=play_selected, **btn_style).pack(side="left", padx=5)
pause_btn = tk.Button(btn_frame, text="Pause", command=toggle_pause, **btn_style)
pause_btn.pack(side="left", padx=5)
tk.Button(btn_frame, text="Stop", command=stop_song, **btn_style).pack(side="left", padx=5)

# --- Volume ---
def on_volume_change(val):
    player.set_volume(float(val) / 100)

volume_slider = tk.Scale(
    root, from_=0, to=100, orient="horizontal", label="Volume",
    command=on_volume_change,
    bg=BG, fg=FG_DIM, troughcolor="#333333",
    activebackground=FG, highlightthickness=0,
    font=("Segoe UI", 8), sliderrelief="flat"
)
volume_slider.set(50)
volume_slider.pack(pady=10, fill="x", padx=40)

update_progress()
root.mainloop()
