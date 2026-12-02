import os

def get_songs(folder):
    songs = []
    for file in os.listdir(folder):
        if file.lower().endswith(".mp3"):
            songs.append(file)
    
    # Show that MP3s were found
    if songs:
        print(f"Found {len(songs)} MP3 file(s):")
        for song in songs:
            print(f"  - {song}")
    else:
        print("No MP3 files found.")
    
    return songs
    get_songs()