import sys
import tkinter as tk
from tkinter import Listbox, messagebox
import os
import library
import player

BG = "#0f0f0f"
CARD = "#1a1a1a"
FG = "#FFA500"
FG_DIM = "#FFA500"

# Change this to the folder where you have your songs.
# You can also pass a folder on the command line (python Main.py /path/to/songs)
# or set the ZENNED_MUSIC environment variable.
MUSIC_FOLDER = os.path.expanduser("~/Music")
if len(sys.argv) > 1:
    MUSIC_FOLDER = sys.argv[1]
elif os.environ.get("ZENNED_MUSIC"):
    MUSIC_FOLDER = os.environ["ZENNED_MUSIC"]
MUSIC_FOLDER = os.path.expanduser(MUSIC_FOLDER.strip().strip('"'))

root = tk.Tk()
root.title("Zenned")
root.geometry("500x550")
root.configure(bg=BG)

# Stop with a clear message if VLC isn't installed
if not player.VLC_AVAILABLE:
    root.withdraw()
    messagebox.showerror(
        "VLC not found",
        "Zenned needs VLC media player to play songs.\n\n"
        "Install VLC from https://www.videolan.org/vlc/ and try again.\n"
        "On Windows, 64-bit Python needs the 64-bit version of VLC."
    )
    sys.exit(1)

title = tk.Label(root, text="Zenned", font=("Inter", 18, "bold"), bg=BG, fg=FG)
title.pack(pady=(20, 2))

subtitle = tk.Label(root, text="An MP3 music player", font=("Inter", 12), bg=BG, fg=FG)
subtitle.pack(pady=(0, 15))

songs = library.get_songs(MUSIC_FOLDER)

listbox = Listbox(
    root, width=50, height=12,
    bg=CARD, fg=FG,
    selectbackground="#333333", selectforeground=FG,
    font=("Inter", 10), relief="flat",
    highlightthickness=0, activestyle="none"
)
listbox.pack(pady=10, padx=20, fill="both", expand=True)

for song in songs:
    listbox.insert(tk.END, song)

# Friendly message in the list instead of an empty box
if not songs:
    if os.path.isdir(MUSIC_FOLDER):
        listbox.insert(tk.END, "No MP3 files found in:")
    else:
        listbox.insert(tk.END, "Music folder not found:")
    listbox.insert(tk.END, MUSIC_FOLDER)
    listbox.insert(tk.END, "See the README to change the music folder.")

current_song_path = None
song_length = 0
is_seeking = False
is_paused = False

progress = tk.Scale(
    root, from_=0, to=100, orient="horizontal", showvalue=0,
    bg=BG, fg=FG_DIM, troughcolor="#333333",
    highlightthickness=0, sliderrelief="flat"
)
progress.pack(fill="x", padx=40, pady=5)

def on_seek_start(event):
    global is_seeking
    is_seeking = True

def on_seek_end(event):
    global is_seeking
    if song_length > 0:
        player.seek(progress.get())
    is_seeking = False

progress.bind("<ButtonPress-1>", on_seek_start)
progress.bind("<ButtonRelease-1>", on_seek_end)

def update_progress():
    if not is_seeking and player.is_playing() and song_length > 0:
        current = player.get_pos()
        if current >= 0:
            progress.set(min(current, song_length))
            current_str = format_time(current)
            total_str = format_time(song_length)
            time_label.config(text=f"{current_str} / {total_str}")
    root.after(500, update_progress)
    
time_label = tk.Label(root, text="0:00 / 0:00", bg=BG, fg=FG_DIM, font=("Inter", 9))
time_label.pack(pady=(0, 5))

def format_time(seconds):
    if seconds < 0:
        seconds = 0
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins}:{secs:02d}"

def play_selected():
    global current_song_path, song_length, is_paused
    selected = listbox.curselection()
    if selected:
        song_name = listbox.get(selected[0])
        # Ignore clicks on the "no songs" message
        if song_name not in songs:
            return
        current_song_path = os.path.join(MUSIC_FOLDER, song_name)
        player.play(current_song_path)
        root.after(300, lambda: update_length())
        is_paused = False
        pause_btn.config(text="Pause")
        time_label.config(text="0:00 / 0:00")

def update_length():
    global song_length
    song_length = player.get_length()
    if song_length > 0:
        progress.config(to=song_length)
        progress.set(0)

def toggle_pause():
    global is_paused
    # Only pause/unpause when a song is actually playing or paused
    if not player.can_pause():
        return
    player.pause()
    is_paused = not is_paused
    pause_btn.config(text="Unpause" if is_paused else "Pause")

def stop_song():
    global is_paused, song_length, current_song_path
    player.stop()
    is_paused = False
    current_song_path = None
    pause_btn.config(text="Pause")
    progress.set(0)
    song_length = 0
    time_label.config(text="0:00 / 0:00")

btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)

btn_style = {
    "bg": "#2a2a2a", "fg": FG,
    "activebackground": "#3a3a3a", "activeforeground": FG,
    "font": ("Inter", 10), "relief": "flat",
    "width": 10, "cursor": "hand2", "bd": 0
}

tk.Button(btn_frame, text="Play", command=play_selected, **btn_style).pack(side="left", padx=5)
pause_btn = tk.Button(btn_frame, text="Pause", command=toggle_pause, **btn_style)
pause_btn.pack(side="left", padx=5)
tk.Button(btn_frame, text="Stop", command=stop_song, **btn_style).pack(side="left", padx=5)

def on_volume_change(val):
    player.set_volume(float(val) / 100)

volume_slider = tk.Scale(
    root, from_=0, to=100, orient="horizontal", label="Volume",
    command=on_volume_change,
    bg=BG, fg=FG_DIM, troughcolor="#333333",
    activebackground=FG, highlightthickness=0,
    font=("Inter", 8), sliderrelief="flat"
)
volume_slider.set(50)
volume_slider.pack(pady=10, fill="x", padx=40)

update_progress()
root.mainloop()
