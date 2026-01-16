"""
Diagnostic script to identify audio playback issues.
"""

import pyaudio
import numpy as np
import time

def test_speaker_output():
    """Test if we can hear sound from speakers by playing a beep."""
    print("\n=== Testing Speaker Output ===")
    print("You should hear a beep tone for 2 seconds...")
    
    p = pyaudio.PyAudio()
    
    try:
        # Generate a simple 440Hz sine wave (musical note A)
        sample_rate = 44100
        duration = 2  # seconds
        frequency = 440  # Hz
        
        # Generate samples
        samples = np.sin(2 * np.pi * np.arange(sample_rate * duration) * frequency / sample_rate)
        samples = (samples * 32767).astype(np.int16)
        
        # Open output stream
        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=sample_rate,
            output=True
        )
        
        # Play the tone
        stream.write(samples.tobytes())
        stream.stop_stream()
        stream.close()
        
        print("[OK] Beep played. Did you hear it? (y/n)")
        return True
        
    except Exception as e:
        print(f"[FAIL] Error playing beep: {e}")
        return False
    finally:
        p.terminate()

def test_microphone_input():
    """Test if microphone is capturing audio."""
    print("\n=== Testing Microphone Input ===")
    print("Speak into your microphone for 3 seconds...")
    print("Monitoring audio levels...\n")
    
    p = pyaudio.PyAudio()
    
    try:
        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=44100,
            input=True,
            frames_per_buffer=1024
        )
        
        max_level = 0
        for i in range(int(44100 / 1024 * 3)):  # 3 seconds
            data = stream.read(1024)
            audio_data = np.frombuffer(data, dtype=np.int16)
            level = np.abs(audio_data).mean()
            max_level = max(max_level, level)
            
            # Show visual indicator
            bars = int(level / 100)
            print(f"\rLevel: {'|' * min(bars, 50)} {int(level):5d}", end='')
        
        print(f"\n\nMax level detected: {int(max_level)}")
        
        stream.stop_stream()
        stream.close()
        
        if max_level > 100:
            print("[OK] Microphone is capturing audio")
            return True
        else:
            print("[WARN] Very low audio levels - microphone might not be working")
            return False
            
    except Exception as e:
        print(f"[FAIL] Error reading microphone: {e}")
        return False
    finally:
        p.terminate()

def test_echo_with_volume():
    """Test echo with volume monitoring."""
    print("\n=== Testing Echo with Volume Monitoring ===")
    print("Speak loudly into your microphone...")
    print("You should hear your voice after 2 seconds.\n")
    
    import queue
    from audio_echo import AudioEcho
    
    # Create a modified version that shows volume levels
    echo = AudioEcho(delay_seconds=2)
    
    try:
        import threading
        
        def run_echo():
            try:
                echo.start()
            except:
                pass
        
        thread = threading.Thread(target=run_echo)
        thread.daemon = True
        thread.start()
        
        # Monitor for 10 seconds
        print("Monitoring for 10 seconds...")
        time.sleep(10)
        
        echo.stop()
        echo.cleanup()
        
        print("\n[OK] Echo test complete")
        return True
        
    except Exception as e:
        print(f"[FAIL] Error in echo test: {e}")
        echo.cleanup()
        return False

def list_all_devices():
    """List all audio devices with detailed info."""
    print("\n=== All Audio Devices ===")
    p = pyaudio.PyAudio()
    
    try:
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            print(f"\nDevice {i}:")
            print(f"  Name: {info['name']}")
            print(f"  Input Channels: {info['maxInputChannels']}")
            print(f"  Output Channels: {info['maxOutputChannels']}")
            print(f"  Default Sample Rate: {info['defaultSampleRate']}")
            print(f"  Host API: {p.get_host_api_info_by_index(info['hostApi'])['name']}")
    finally:
        p.terminate()

if __name__ == "__main__":
    print("=" * 60)
    print("AUDIO DIAGNOSTICS")
    print("=" * 60)
    
    # List all devices first
    list_all_devices()
    
    input("\nPress Enter to test speaker output...")
    test_speaker_output()
    
    input("\nPress Enter to test microphone input...")
    test_microphone_input()
    
    input("\nPress Enter to test echo with monitoring...")
    test_echo_with_volume()
    
    print("\n" + "=" * 60)
    print("DIAGNOSTICS COMPLETE")
    print("=" * 60)
    print("\nIf you didn't hear the beep or echo:")
    print("1. Check your speaker/headphone volume")
    print("2. Make sure the correct output device is selected in Windows")
    print("3. Try using headphones instead of speakers")
    print("4. Check Windows Sound settings")
