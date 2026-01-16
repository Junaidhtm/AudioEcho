"""
Enhanced Audio Echo Application with volume monitoring and debugging
Captures audio from the microphone and plays it back with a 2-second delay.
"""

import pyaudio
import threading
import queue
import time
import sys
import numpy as np

class AudioEcho:
    def __init__(self, delay_seconds=2, show_levels=True):
        """
        Initialize the Audio Echo application.
        
        Args:
            delay_seconds (float): Delay in seconds before playing back audio
            show_levels (bool): Show audio level monitoring
        """
        self.delay_seconds = delay_seconds
        self.show_levels = show_levels
        self.CHUNK = 1024  # Number of frames per buffer
        self.FORMAT = pyaudio.paInt16  # 16-bit audio
        self.CHANNELS = 1  # Mono audio
        self.RATE = 44100  # Sample rate (44.1kHz)
        
        # Calculate buffer size for the delay
        self.buffer_size = int(self.RATE / self.CHUNK * self.delay_seconds)
        
        # Thread-safe queue to store audio chunks
        self.audio_queue = queue.Queue(maxsize=self.buffer_size + 10)
        
        # PyAudio instance
        self.p = pyaudio.PyAudio()
        
        # Control flags
        self.running = False
        self.input_stream = None
        self.output_stream = None
        
        # Monitoring
        self.input_level = 0
        self.output_level = 0
        
    def list_audio_devices(self):
        """List all available audio devices."""
        print("\n=== Available Audio Devices ===")
        info = self.p.get_host_api_info_by_index(0)
        num_devices = info.get('deviceCount')
        
        for i in range(num_devices):
            device_info = self.p.get_device_info_by_host_api_device_index(0, i)
            print(f"Device {i}: {device_info.get('name')}")
            print(f"  Max Input Channels: {device_info.get('maxInputChannels')}")
            print(f"  Max Output Channels: {device_info.get('maxOutputChannels')}")
            print(f"  Default Sample Rate: {device_info.get('defaultSampleRate')}")
            print()
    
    def audio_input_callback(self, in_data, frame_count, time_info, status):
        """
        Callback function for audio input stream.
        Captures audio and adds it to the queue.
        """
        if self.running:
            # Monitor input level
            if self.show_levels:
                audio_data = np.frombuffer(in_data, dtype=np.int16)
                self.input_level = int(np.abs(audio_data).mean())
            
            try:
                self.audio_queue.put(in_data, block=False)
            except queue.Full:
                # If queue is full, remove oldest item and add new one
                try:
                    self.audio_queue.get_nowait()
                    self.audio_queue.put(in_data, block=False)
                except:
                    pass
        return (in_data, pyaudio.paContinue)
    
    def audio_output_callback(self, in_data, frame_count, time_info, status):
        """
        Callback function for audio output stream.
        Retrieves audio from the queue and plays it back.
        """
        if self.running and not self.audio_queue.empty():
            try:
                data = self.audio_queue.get(block=False)
                
                # Monitor output level
                if self.show_levels:
                    audio_data = np.frombuffer(data, dtype=np.int16)
                    self.output_level = int(np.abs(audio_data).mean())
                
                return (data, pyaudio.paContinue)
            except queue.Empty:
                # Return silence if queue is empty
                self.output_level = 0
                return (b'\x00' * frame_count * self.CHANNELS * 2, pyaudio.paContinue)
        else:
            # Return silence
            self.output_level = 0
            return (b'\x00' * frame_count * self.CHANNELS * 2, pyaudio.paContinue)
    
    def monitor_levels(self):
        """Display audio levels in real-time."""
        while self.running:
            if self.show_levels:
                in_bars = int(self.input_level / 100)
                out_bars = int(self.output_level / 100)
                
                print(f"\rIN:  [{'=' * min(in_bars, 30):30s}] {self.input_level:5d}  |  "
                      f"OUT: [{'=' * min(out_bars, 30):30s}] {self.output_level:5d}  ", end='')
            time.sleep(0.05)
    
    def start(self):
        """Start the audio echo application."""
        print(f"\nStarting Audio Echo Application")
        print(f"Delay: {self.delay_seconds} seconds")
        print(f"Sample Rate: {self.RATE} Hz")
        print(f"Channels: {self.CHANNELS} (Mono)")
        print(f"Chunk Size: {self.CHUNK} frames")
        print(f"\nNote: Speak LOUDLY into your microphone.")
        print(f"You will hear it played back after {self.delay_seconds} seconds.")
        
        if self.show_levels:
            print(f"\nMonitoring audio levels:")
            print(f"IN = microphone input, OUT = speaker output")
            print(f"If IN shows activity but OUT doesn't, check your speaker volume!")
        
        print(f"\nPress Ctrl+C to stop.\n")
        
        self.running = True
        
        try:
            # Open input stream (microphone)
            self.input_stream = self.p.open(
                format=self.FORMAT,
                channels=self.CHANNELS,
                rate=self.RATE,
                input=True,
                frames_per_buffer=self.CHUNK,
                stream_callback=self.audio_input_callback
            )
            
            # Fill buffer with silence for initial delay
            silence = b'\x00' * self.CHUNK * self.CHANNELS * 2
            for _ in range(self.buffer_size):
                self.audio_queue.put(silence)
            
            # Open output stream (speakers)
            self.output_stream = self.p.open(
                format=self.FORMAT,
                channels=self.CHANNELS,
                rate=self.RATE,
                output=True,
                frames_per_buffer=self.CHUNK,
                stream_callback=self.audio_output_callback
            )
            
            # Start streams
            self.input_stream.start_stream()
            self.output_stream.start_stream()
            
            print("Audio echo is running...\n")
            
            # Start monitoring thread
            if self.show_levels:
                monitor_thread = threading.Thread(target=self.monitor_levels)
                monitor_thread.daemon = True
                monitor_thread.start()
            
            # Keep the application running
            while self.running and self.input_stream.is_active() and self.output_stream.is_active():
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\n\nStopping audio echo...")
            self.stop()
        except Exception as e:
            print(f"\nError: {e}")
            import traceback
            traceback.print_exc()
            self.stop()
    
    def stop(self):
        """Stop the audio echo application."""
        self.running = False
        
        if self.input_stream:
            self.input_stream.stop_stream()
            self.input_stream.close()
        
        if self.output_stream:
            self.output_stream.stop_stream()
            self.output_stream.close()
        
        print("\nAudio echo stopped.")
    
    def cleanup(self):
        """Clean up resources."""
        self.stop()
        self.p.terminate()
        print("Cleanup complete.")


def main():
    """Main function to run the audio echo application."""
    print("=" * 50)
    print("AUDIO ECHO APPLICATION")
    print("=" * 50)
    
    # Create audio echo instance with level monitoring
    echo = AudioEcho(delay_seconds=2, show_levels=True)
    
    # Optionally list available devices
    # Uncomment the next line to see all audio devices
    # echo.list_audio_devices()
    
    try:
        # Start the echo
        echo.start()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
    finally:
        echo.cleanup()
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
