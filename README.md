# AdsStop

Automatically mutes Spotify when an ad is playing and unmutes when music resumes. Only Spotify's audio is affected — your system volume stays untouched.

## How it works

Every second, the script reads Spotify's window title using the Windows API. Spotify updates its window title to reflect what's currently playing:

| Spotify state | Window title |
|---------------|-------------|
| Playing a song | `Artist - Song Name` |
| Playing an ad | `Advertisement` |
| Paused | `Spotify` |

When the title signals an ad, the script mutes only Spotify's audio session via the Windows Core Audio API (`pycaw`). As soon as music resumes, it unmutes automatically.

## Requirements

- Windows 10 / 11
- Python 3.10+
- Spotify desktop app (not the browser version)

## Installation

**1. Clone the repo**

```bash
git clone https://github.com/otman-dev/adsStop.git
cd adsStop
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The script prints a log line each time it mutes or unmutes:

```
Spotify Ad Muter running. Press Ctrl+C to stop.

[AD]    Muting  — title: 'Advertisement'
[MUSIC] Unmuting — title: 'Tame Impala - The Less I Know The Better'
```

Press `Ctrl+C` to stop — Spotify will be unmuted automatically on exit.

## Run silently at startup (optional)

To have it start with Windows without a console window:

1. Create a shortcut to `main.py`
2. Change the target to use `pythonw.exe` instead of `python.exe`
3. Move the shortcut to your Startup folder: press `Win+R`, type `shell:startup`, press Enter

## Dependencies

| Package | Purpose |
|---------|---------|
| `pywin32` | Read Spotify window titles via Win32 API |
| `pycaw` | Control per-app audio sessions |
| `psutil` | Match window handles to process names |
| `comtypes` | COM interface required by pycaw |
