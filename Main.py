import tkinter as tk
from tkinter import Listbox
import os
import library
import player

BG = "#0f0f0f"
CARD = "#1a1a1a"
CARD_HOVER = "#252525"
FG = "#FFA500"
FG_DIM = "#FFA500"
ACCENT = "#ffffff" 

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
    root,
    width=50,
    height=12,
    bg=CARD,
    fg=FG,
    selectbackground="#333333",
    selectforeground=FG,
    font=("Segoe UI", 10),
    relief="flat",
    highlightthickness=0,
    activestyle="none"
)
listbox.pack(pady=10, padx=20, fill="both", expand=True)

for song in songs:
    listbox.insert(tk.END, song)

def play_selected():
    selected = listbox.curselection()
    if selected:
        song_name = listbox.get(selected[0])
        song_path = os.path.join(MUSIC_FOLDER, song_name)
        player.play(song_path)

is_paused = False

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

btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)


btn_style = {
    "bg": "#2a2a2a",
    "fg": FG,
    "activebackground": "#3a3a3a",
    "activeforeground": FG,
    "font": ("Segoe UI", 10),
    "relief": "flat",
    "width": 10,
    "cursor": "hand2",
    "bd": 0
}

tk.Button(btn_frame, text="Play", command=play_selected, **btn_style).pack(side="left", padx=5)
pause_btn = tk.Button(btn_frame, text="Pause", command=toggle_pause, **btn_style)
pause_btn.pack(side="left", padx=5)
tk.Button(btn_frame, text="Stop", command=player.stop, **btn_style).pack(side="left", padx=5)

def on_volume_change(val):
    player.set_volume(float(val) / 100)

volume_slider = tk.Scale(
    root,
    from_=0,
    to=100,
    orient="horizontal",
    label="Volume",
    command=on_volume_change,
    bg=BG,
    fg=FG_DIM,
    troughcolor="#333333",
    activebackground=FG,
    highlightthickness=0,
    font=("Segoe UI", 8),
    sliderrelief="flat"
)
volume_slider.set(50)
volume_slider.pack(pady=10, fill="x", padx=40)

root.mainloop()
