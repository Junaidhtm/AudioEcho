"""
Simple speaker test - plays a beep to verify your speakers work.
"""

import pyaudio
import numpy as np

def play_beep():
    """Play a simple beep tone."""
    print("=" * 50)
    print("SPEAKER TEST")
    print("=" * 50)
    print("\nPlaying a 2-second beep at 440Hz (musical note A)...")
    print("If you can hear this, your speakers are working!\n")
    
    p = pyaudio.PyAudio()
    
    try:
        # Parameters
        sample_rate = 44100
        duration = 2  # seconds
        frequency = 440  # Hz (musical note A)
        
        # Generate sine wave
        t = np.linspace(0, duration, int(sample_rate * duration))
        samples = np.sin(2 * np.pi * frequency * t)
        
        # Convert to 16-bit integers
        samples = (samples * 32767).astype(np.int16)
        
        # Open stream
        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=sample_rate,
            output=True
        )
        
        # Play
        stream.write(samples.tobytes())
        
        # Cleanup
        stream.stop_stream()
        stream.close()
        
        print("\n[OK] Beep complete!")
        print("\nDid you hear the beep?")
        print("- YES: Your speakers work! The echo app should work too.")
        print("- NO: Check your speaker volume and connections.")
        
    except Exception as e:
        print(f"\n[ERROR] Failed to play beep: {e}")
        print("\nTroubleshooting:")
        print("1. Check if your speakers/headphones are connected")
        print("2. Check Windows volume settings")
        print("3. Try a different audio output device")
    
    finally:
        p.terminate()

if __name__ == "__main__":
    play_beep()
