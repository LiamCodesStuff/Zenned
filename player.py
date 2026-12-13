import vlc

instance = vlc.Instance()
player = instance.media_player_new()

def play(song_path):
    media = instance.media_new(song_path)
    player.set_media(media)
    player.play()

def pause():
    player.pause()

def unpause():
    player.pause()  

def stop():
    player.stop()

def set_volume(level):
    player.audio_set_volume(int(level * 100))

def get_length():
    length = player.get_length()  
    return length / 1000 if length > 0 else 0

def get_pos():
    return player.get_time() / 1000

def seek(seconds):
    player.set_time(int(seconds * 1000))  

def is_playing():
    return player.is_playing()