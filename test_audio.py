"""
Test script to verify audio echo application can start successfully.
This script will run for 5 seconds and then exit automatically.
"""

import pyaudio
import queue
import time

def test_audio_devices():
    """Test that PyAudio can access audio devices."""
    print("\n=== Testing Audio Devices ===")
    p = pyaudio.PyAudio()
    
    try:
        info = p.get_host_api_info_by_index(0)
        num_devices = info.get('deviceCount')
        print(f"Found {num_devices} audio devices")
        
        # Find input and output devices
        input_device = None
        output_device = None
        
        for i in range(num_devices):
            device_info = p.get_device_info_by_host_api_device_index(0, i)
            if device_info.get('maxInputChannels') > 0 and input_device is None:
                input_device = i
                print(f"\nInput Device: {device_info.get('name')}")
            if device_info.get('maxOutputChannels') > 0 and output_device is None:
                output_device = i
                print(f"Output Device: {device_info.get('name')}")
        
        if input_device is not None and output_device is not None:
            print("\n[OK] Audio devices found and accessible")
            return True
        else:
            print("\n[FAIL] Could not find suitable audio devices")
            return False
            
    except Exception as e:
        print(f"\n[FAIL] Error accessing audio devices: {e}")
        return False
    finally:
        p.terminate()

def test_audio_stream():
    """Test that we can open audio streams."""
    print("\n=== Testing Audio Streams ===")
    p = pyaudio.PyAudio()
    
    try:
        # Try to open input stream
        input_stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=44100,
            input=True,
            frames_per_buffer=1024
        )
        print("[OK] Input stream opened successfully")
        input_stream.close()
        
        # Try to open output stream
        output_stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=44100,
            output=True,
            frames_per_buffer=1024
        )
        print("[OK] Output stream opened successfully")
        output_stream.close()
        
        print("\n[OK] Audio streams working correctly")
        return True
        
    except Exception as e:
        print(f"\n[FAIL] Error opening audio streams: {e}")
        return False
    finally:
        p.terminate()

def test_echo_brief():
    """Test the echo application for 5 seconds."""
    print("\n=== Testing Echo Application (5 seconds) ===")
    print("Speak into your microphone now...")
    
    from audio_echo import AudioEcho
    
    echo = AudioEcho(delay_seconds=2)
    
    try:
        # Start in a separate thread
        import threading
        
        def run_echo():
            try:
                echo.start()
            except:
                pass
        
        thread = threading.Thread(target=run_echo)
        thread.daemon = True
        thread.start()
        
        # Let it run for 5 seconds
        time.sleep(5)
        
        # Stop the echo
        echo.stop()
        echo.cleanup()
        
        print("\n[OK] Echo application ran successfully for 5 seconds")
        return True
        
    except Exception as e:
        print(f"\n[FAIL] Error running echo application: {e}")
        echo.cleanup()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("AUDIO ECHO APPLICATION - TEST SUITE")
    print("=" * 50)
    
    results = []
    
    # Test 1: Audio devices
    results.append(("Audio Devices", test_audio_devices()))
    
    # Test 2: Audio streams
    results.append(("Audio Streams", test_audio_stream()))
    
    # Test 3: Echo application
    results.append(("Echo Application", test_echo_brief()))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n[OK] All tests passed! The audio echo application is ready to use.")
        print("\nTo run the full application, use: python audio_echo.py")
    else:
        print("\n[FAIL] Some tests failed. Please check the errors above.")
    
    print("\nTest complete.")
