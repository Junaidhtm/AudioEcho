# Audio Echo Application 🎵

A Python application that captures audio from your microphone and plays it back with a 2-second delay, creating a real-time echo effect.

## Features

- **Real-time Audio Capture**: Captures audio from your default microphone
- **Configurable Delay**: 2-second delay by default (easily adjustable)
- **Low Latency**: Uses PyAudio's callback mode for efficient audio processing
- **Thread-Safe**: Implements proper buffering with thread-safe queues
- **User-Friendly**: Simple start/stop controls with informative console output

## Requirements

- Python 3.7 or higher
- PyAudio library
- Working microphone and speakers/headphones

## Installation

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install PyAudio (Windows-specific)

On Windows, PyAudio might require additional steps:

**Option 1: Using pip (recommended)**
```bash
pip install pyaudio
```

**Option 2: If pip fails, download pre-built wheel**
1. Visit: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
2. Download the appropriate `.whl` file for your Python version
3. Install using: `pip install path/to/downloaded/file.whl`

**Option 3: Using pipwin**
```bash
pip install pipwin
pipwin install pyaudio
```

## Usage

### Basic Usage

Run the application:

```bash
python audio_echo.py
```

The application will:
1. Start capturing audio from your microphone
2. Buffer the audio for 2 seconds
3. Play it back through your speakers

**To stop**: Press `Ctrl+C`

### Adjusting the Delay

Edit `audio_echo.py` and modify the delay parameter:

```python
echo = AudioEcho(delay_seconds=3)  # Change to 3 seconds
```

### Listing Audio Devices

Uncomment this line in `audio_echo.py` to see all available audio devices:

```python
echo.list_audio_devices()
```

## How It Works

1. **Audio Capture**: The application opens an input stream to capture audio from your microphone in real-time
2. **Buffering**: Audio chunks are stored in a thread-safe queue
3. **Delay**: The queue is pre-filled with silence to create the initial delay
4. **Playback**: An output stream reads from the queue and plays the delayed audio

## Configuration

You can adjust these parameters in the `AudioEcho` class:

- `CHUNK`: Number of frames per buffer (default: 1024)
- `FORMAT`: Audio format (default: 16-bit PCM)
- `CHANNELS`: Number of audio channels (default: 1 for mono)
- `RATE`: Sample rate in Hz (default: 44100)

## Troubleshooting

### No audio input/output

- **Check microphone permissions**: Ensure your application has permission to access the microphone
- **Test your devices**: Use the `list_audio_devices()` method to verify your devices are detected
- **Try different devices**: You can specify input/output device indices in the `p.open()` calls

### PyAudio installation fails

- **Windows**: Try using `pipwin` or download pre-built wheels
- **Error messages**: Look for missing PortAudio library errors and install PortAudio separately

### Feedback/Echo loop

- **Use headphones**: To prevent feedback, use headphones instead of speakers
- **Lower volume**: Reduce speaker volume to minimize feedback
- **Adjust distance**: Move the microphone away from speakers

### Audio quality issues

- **Adjust CHUNK size**: Smaller chunks = lower latency but more CPU usage
- **Change sample rate**: Try different rates (22050, 44100, 48000)
- **Use stereo**: Change `CHANNELS` to 2 for stereo audio

## Technical Details

- **Language**: Python 3
- **Audio Library**: PyAudio (PortAudio wrapper)
- **Threading**: Uses callback-based audio processing for low latency
- **Buffer Management**: Thread-safe queue with automatic overflow handling

## Notes

⚠️ **Important**: This application captures from your **microphone**, not from system audio (like music playing from Spotify). To capture system audio:

- **Windows**: Enable "Stereo Mix" in your sound settings
- **Alternative**: Use virtual audio cable software (e.g., VB-Audio Virtual Cable)

## License

This project is open source and available for educational purposes.

## Author

Created as a learning project for real-time audio processing with Python.
