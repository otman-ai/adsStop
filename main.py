import time
import sys
import win32gui
import win32process
import psutil
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume


def get_spotify_title() -> str | None:
    """Return the main Spotify window title, or None if Spotify isn't running."""
    result = []

    def _cb(hwnd, _):
        if not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd)
        if not title:
            return
        try:
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            name = psutil.Process(pid).name().lower()
            if "spotify" in name:
                result.append(title)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    win32gui.EnumWindows(_cb, None)
    print("Results:", result)
    # Prefer the most informative title (longest)
    return max(result, key=len) if result else None


def set_spotify_mute(mute: bool) -> None:
    """Mute or unmute only Spotify's audio session."""
    for session in AudioUtilities.GetAllSessions():
        if session.Process and "spotify" in session.Process.name().lower():
            vol = session._ctl.QueryInterface(ISimpleAudioVolume)
            vol.SetMute(mute, None)


def is_ad(title: str) -> bool:
    """Return True when the title signals an ad is playing."""
    return title.strip().lower() == "advertisement" or title.strip().lower() == "موسيقى من غير فواصل." or title.strip().lower() == "Toute votre musique, sans pub."


def main() -> None:
    print("Spotify Ad Muter running. Press Ctrl+C to stop.\n")
    muted = False

    while True:
        title = get_spotify_title()

        if title is None:
            # Spotify not open — make sure we're not stuck muted
            if muted:
                set_spotify_mute(False)
                muted = False
            time.sleep(2)
            continue

        ad_playing = is_ad(title)

        if ad_playing and not muted:
            print(f"[AD]    Muting  — title: {title!r}")
            set_spotify_mute(True)
            muted = True
        elif not ad_playing and muted:
            print(f"[MUSIC] Unmuting — title: {title!r}")
            set_spotify_mute(False)
            muted = False

        time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Always unmute on exit so you're not left silent
        set_spotify_mute(False)
        print("\nStopped. Spotify unmuted.")
        sys.exit(0)
