import os

def get_songs(folder):
    songs = []
    if not os.path.isdir(folder):
        print(f"Music folder not found: {folder}")
        return songs

    try:
        files = os.listdir(folder)
    except OSError as e:
        print(f"Could not read music folder {folder}: {e}")
        return songs

    for file in files:
        if file.lower().endswith(".mp3"):
            songs.append(file)

    songs.sort(key=str.lower)  

    if songs:
        print(f"Found {len(songs)} MP3 file(s):")
        for song in songs:
            print(f"  - {song}")
    else:
        print("No MP3 files found.")

    return songs
