# Zenned

Zenned is a simple desktop MP3 music player written in Python. It uses Tkinter for the window and VLC (through `python-vlc`) to play your songs.

<!-- Add a screenshot: save it as screenshot.png in the repo root, then remove this comment. -->
![Zenned screenshot](screenshot.png)

## Features

- Lists the MP3 files in your music folder, sorted alphabetically
- Play the selected song from the list
- Pause / unpause and stop playback
- Progress bar you can drag to skip to a different part of the song
- Current time and total song length shown under the progress bar
- Volume slider
- Dark theme with orange accents
- Shows a friendly message instead of crashing if the music folder is missing or has no MP3s

## Requirements

- Python 3.8 or newer (Tkinter is included with most Python installs)
- **VLC media player installed on your system** (see below)
- The `python-vlc` package (installed from `requirements.txt`)

> **VLC must be installed separately.** `pip install python-vlc` only installs the Python wrapper; it does not install VLC itself. On Windows, 64-bit Python needs the 64-bit version of VLC (32-bit Python needs 32-bit VLC).

### Supported file types

Zenned lists and plays `.mp3` files (the extension check is case-insensitive, so `.MP3` works too). Only files directly inside the music folder are listed; subfolders are not searched.

## Installation

1. Clone the repository and go into it:

   ```bash
   git clone https://github.com/LiamCodesStuff/Zenned.git
   cd Zenned
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   - Windows: `.venv\Scripts\activate`
   - Linux / macOS: `source .venv/bin/activate`

3. Install the Python requirements:

   ```bash
   pip install -r requirements.txt
   ```

4. Install VLC media player if you don't already have it:

   | System | How to install |
   | --- | --- |
   | Windows | Download from [videolan.org/vlc](https://www.videolan.org/vlc/) |
   | macOS | Download from [videolan.org/vlc](https://www.videolan.org/vlc/) or run `brew install --cask vlc` |
   | Arch Linux | `sudo pacman -S vlc` |
   | Debian / Ubuntu | `sudo apt install vlc` |
   | Fedora | `sudo dnf install vlc` |

   On Linux, Tkinter sometimes has to be installed separately, for example `sudo apt install python3-tk` on Debian/Ubuntu.

## How to run

```bash
python Main.py
```

On some systems the command is `python3` instead of `python`.

Select a song in the list and click **Play**. Use **Pause** and **Stop** to control playback, drag the progress bar to seek, and use the volume slider to change the volume.

## Changing the music folder

By default, Zenned looks for songs in your `Music` folder (`~/Music`, which is `C:\Users\<you>\Music` on Windows). There are three ways to use a different folder:

1. **Edit the setting** near the top of `Main.py`:

   ```python
   MUSIC_FOLDER = os.path.expanduser("~/Music")
   ```

   For example, on Windows:

   ```python
   MUSIC_FOLDER = "C:/Users/YourName/Music/MP3"
   ```

   Or on Linux / macOS:

   ```python
   MUSIC_FOLDER = os.path.expanduser("~/Music/MP3")
   ```

2. **Pass the folder when you start the app:**

   ```bash
   python Main.py "/path/to/your/songs"
   ```

3. **Set the `ZENNED_MUSIC` environment variable** to the folder path before running the app.

A folder given on the command line is used first, then `ZENNED_MUSIC`, then the `MUSIC_FOLDER` setting.

If the folder doesn't exist or has no MP3 files, the song list shows a message telling you so, and the buttons won't crash the app.
