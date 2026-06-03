import os
import time
import pygame as pg

# Import project setup to initialize pygame and load assets
from source import setup, constants as c
try:
    # Increase available channels and set full volume per channel
    pg.mixer.set_num_channels(32)
    for ch in range(pg.mixer.get_num_channels()):
        try:
            pg.mixer.Channel(ch).set_volume(1.0)
        except Exception:
            pass
except Exception:
    pass


def play_sfx():
    print("== Testing Sound Effects (SFX) ==")
    if not setup.SFX:
        print("No SFX found. Make sure resources/sounds contains wav/mp3/ogg files.")
        return

    # Lower the volume a bit for comfort
    for name, snd in setup.SFX.items():
        try:
            snd.set_volume(1.0)
        except Exception:
            pass

    # Play each sfx briefly
    print(f"Loaded {len(setup.SFX)} SFX files: {', '.join(sorted(setup.SFX.keys()))}")
    for name in sorted(setup.SFX.keys()):
        length = 0.0
        try:
            length = setup.SFX[name].get_length()
        except Exception:
            pass
        print(f"Playing SFX: {name} (len={length:.2f}s)")
        try:
            setup.SFX[name].play()
        except Exception as e:
            print(f"  ERROR playing {name}: {e}")
        # Sleep roughly sound length, max 1.5s
        time.sleep(min(max(length + 0.1, 0.5), 1.5))

    # Wait until mixer finishes
    while pg.mixer.get_busy():
        time.sleep(0.1)


def play_music():
    print("\n== Testing Music ==")
    music_keys = [c.MUSIC_MAIN_THEME, c.MUSIC_MAIN_THEME_FAST]
    for key in music_keys:
        if key in setup.MUSIC:
            path = setup.MUSIC[key]
            print(f"Playing MUSIC: {key} -> {path}")
            try:
                pg.mixer.music.load(path)
                pg.mixer.music.set_volume(0.8)
                pg.mixer.music.play()
                time.sleep(2.0)
            except Exception as e:
                print(f"  ERROR playing music {key}: {e}")
        else:
            print(f"Music key not found: {key}")
    pg.mixer.music.stop()


def diagnostic_beep():
    """Generate and play a short diagnostic beep to verify audio output."""
    try:
        from source.sound_generator import generate_simple_sound, save_wav
        sounds_dir = os.path.join("resources", "sounds")
        os.makedirs(sounds_dir, exist_ok=True)
        beep_path = os.path.join(sounds_dir, "diag_beep.wav")
        data = generate_simple_sound(frequency=880, duration=0.4, volume=0.9)
        save_wav(beep_path, data)
        print(f"Playing diagnostic beep: {beep_path}")
        snd = pg.mixer.Sound(beep_path)
        snd.set_volume(1.0)
        snd.play()
        time.sleep(0.6)
    except Exception as e:
        print(f"Could not generate/play diagnostic beep: {e}")


def main():
    print("Mixer init:", pg.mixer.get_init())
    print("Num channels:", pg.mixer.get_num_channels())
    print("SDL_AUDIODRIVER:", os.environ.get('SDL_AUDIODRIVER'))
    print("Listing resources/sounds:")
    try:
        print(os.listdir(os.path.join("resources", "sounds")))
    except Exception as e:
        print("  Could not list sounds dir:", e)
    diagnostic_beep()
    play_sfx()
    play_music()
    print("\nAll audio tests completed.")


if __name__ == "__main__":
    main()
