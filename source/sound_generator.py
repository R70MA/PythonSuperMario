import pygame as pg
import os
import array
import wave
import math

def generate_mario_jump(volume=0.3):
    """Generate Mario jump sound - rising pitch"""
    sample_rate = 44100
    duration = 0.15
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        # Rising frequency from 400Hz to 600Hz
        frequency = 400 + (200 * (i / n_samples))
        # Square wave with envelope
        envelope = 1.0 - (i / n_samples) * 0.5
        value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
        sound_data.append(int(value))
        sound_data.append(int(value))
    
    return sound_data

def generate_mario_coin(volume=0.3):
    """Generate Mario coin sound - two quick beeps"""
    sample_rate = 44100
    duration = 0.1
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        # Two tones: 988Hz and 1319Hz (B5 and E6)
        if i < n_samples // 2:
            frequency = 988
        else:
            frequency = 1319
        # Square wave with quick decay
        envelope = 1.0 if i < n_samples // 2 else 0.7
        value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
        sound_data.append(int(value))
        sound_data.append(int(value))
    
    return sound_data

def generate_mario_powerup(volume=0.4):
    """Generate Mario powerup sound - ascending arpeggio"""
    sample_rate = 44100
    duration = 0.3
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    notes = [523, 659, 784, 1047]  # C5, E5, G5, C6
    samples_per_note = n_samples // len(notes)
    
    for note_idx, frequency in enumerate(notes):
        for i in range(samples_per_note):
            t = i / sample_rate
            envelope = 1.0 - (i / samples_per_note) * 0.3
            value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
            sound_data.append(int(value))
            sound_data.append(int(value))
    
    return sound_data

def generate_mario_death(volume=0.4):
    """Generate Mario death sound - descending melody"""
    sample_rate = 44100
    duration = 0.6
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    notes = [523, 494, 440, 392, 349, 294, 262]  # Descending scale
    samples_per_note = n_samples // len(notes)
    
    for note_idx, frequency in enumerate(notes):
        for i in range(samples_per_note):
            t = i / sample_rate
            envelope = 1.0 - (i / samples_per_note) * 0.5
            value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
            sound_data.append(int(value))
            sound_data.append(int(value))
    
    return sound_data

def generate_mario_stomp(volume=0.4):
    """Generate Mario stomp sound - quick low thud"""
    sample_rate = 44100
    duration = 0.08
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        frequency = 300
        envelope = 1.0 - (i / n_samples) * 0.8
        value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
        sound_data.append(int(value))
        sound_data.append(int(value))
    
    return sound_data

def generate_mario_bump(volume=0.3):
    """Generate Mario bump sound - short impact"""
    sample_rate = 44100
    duration = 0.05
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        frequency = 350
        envelope = 1.0 - (i / n_samples) * 0.9
        value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
        sound_data.append(int(value))
        sound_data.append(int(value))
    
    return sound_data

def generate_mario_fireball(volume=0.3):
    """Generate Mario fireball sound - high pitch"""
    sample_rate = 44100
    duration = 0.12
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        frequency = 800 + (100 * (i / n_samples))
        envelope = 1.0 - (i / n_samples) * 0.7
        value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
        sound_data.append(int(value))
        sound_data.append(int(value))
    
    return sound_data

def generate_mario_powerdown(volume=0.3):
    """Generate Mario powerdown sound - descending"""
    sample_rate = 44100
    duration = 0.35
    n_samples = int(sample_rate * duration)
    
    sound_data = array.array('h')
    notes = [523, 494, 440, 392, 349]  # Descending
    samples_per_note = n_samples // len(notes)
    
    for note_idx, frequency in enumerate(notes):
        for i in range(samples_per_note):
            t = i / sample_rate
            envelope = 1.0 - (i / samples_per_note) * 0.4
            value = 32767 * volume * envelope if int(t * frequency * 2) % 2 == 0 else -32767 * volume * envelope
            sound_data.append(int(value))
            sound_data.append(int(value))
    
    return sound_data

def generate_simple_sound(frequency=440, duration=0.1, volume=0.5):
    """Generate a simple beep sound using pygame"""
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    
    # Generate square wave (simpler than sine wave)
    sound_data = array.array('h')
    for i in range(n_samples):
        t = i / sample_rate
        # Square wave
        value = 32767 * volume if int(t * frequency * 2) % 2 == 0 else -32767 * volume
        sound_data.append(int(value))
        sound_data.append(int(value))  # Stereo
    
    return sound_data

def generate_simple_melody(notes, duration=0.2, volume=0.3):
    """Generate a simple melody from a list of frequencies"""
    sample_rate = 44100
    total_samples = int(sample_rate * duration * len(notes))
    samples_per_note = int(sample_rate * duration)
    
    sound_data = array.array('h')
    
    for note_idx, frequency in enumerate(notes):
        start_sample = note_idx * samples_per_note
        for i in range(samples_per_note):
            t = i / sample_rate
            # Square wave for each note
            value = 32767 * volume if int(t * frequency * 2) % 2 == 0 else -32767 * volume
            sound_data.append(int(value))
            sound_data.append(int(value))  # Stereo
    
    return sound_data

def save_wav(filename, sound_data, sample_rate=44100):
    """Save sound data as WAV file"""
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(2)  # Stereo
        wav_file.setsampwidth(2)  # 2 bytes per sample (16-bit)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(sound_data.tobytes())

def create_all_sounds():
    """Create all required sound effects"""
    sounds_dir = os.path.join("resources", "sounds")
    
    # Ensure directory exists
    if not os.path.exists(sounds_dir):
        os.makedirs(sounds_dir)
    
    # Generate Mario-like sounds
    sounds = {
        'jump': generate_mario_jump(volume=0.3),
        'coin': generate_mario_coin(volume=0.3),
        'powerup': generate_mario_powerup(volume=0.4),
        'powerdown': generate_mario_powerdown(volume=0.3),
        'kick': generate_simple_sound(frequency=400, duration=0.15, volume=0.4),
        'stomp': generate_mario_stomp(volume=0.4),
        'death': generate_mario_death(volume=0.4),
        'bump': generate_mario_bump(volume=0.3),
        'fireball': generate_mario_fireball(volume=0.3),
        'break_block': generate_simple_sound(frequency=450, duration=0.15, volume=0.4),
        'flagpole': generate_simple_sound(frequency=500, duration=0.3, volume=0.3),
        'stage_clear': generate_simple_sound(frequency=784, duration=0.5, volume=0.4),
        'game_over': generate_simple_sound(frequency=196, duration=1.0, volume=0.4),
    }
    
    # Save sounds as WAV files
    for name, sound_data in sounds.items():
        filename = os.path.join(sounds_dir, f"{name}.wav")
        try:
            save_wav(filename, sound_data)
            print(f"Created: {filename}")
        except Exception as e:
            print(f"Error creating {filename}: {e}")
    
    # Generate Mario-like background music
    # Main theme melody (simplified)
    melody = [523, 587, 659, 698, 784, 698, 659, 587, 523, 587, 659, 698, 784, 880, 784, 698,
              659, 587, 523, 587, 659, 698, 784, 698, 659, 587, 523, 587, 659, 698, 784, 880]
    music_data = generate_simple_melody(melody, duration=0.2, volume=0.15)
    music_filename = os.path.join(sounds_dir, "main_theme.wav")
    save_wav(music_filename, music_data)
    print(f"Created: {music_filename}")
    
    print("All Mario-like sounds generated successfully!")

if __name__ == "__main__":
    create_all_sounds()
