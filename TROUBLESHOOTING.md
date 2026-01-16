# Troubleshooting Audio Echo Issues

## Quick Diagnosis

Run these tests in order:

### 1. Test Your Speakers
```bash
python test_speaker.py
```
**Expected:** You should hear a 2-second beep tone.
- ✅ **Heard it?** Your speakers work! Continue to step 2.
- ❌ **Didn't hear it?** Fix your speakers first (see "Speaker Issues" below)

### 2. Run the Enhanced Echo App
```bash
python audio_echo.py
```

The app now shows **real-time volume levels**:
```
IN:  [========] 1234  |  OUT: [========] 1234
```

- **IN** = Microphone input level
- **OUT** = Speaker output level

### What to Look For:

#### Scenario A: Both IN and OUT show activity
✅ **Everything is working!** You should hear the echo.
- If you still don't hear it, check your speaker volume

#### Scenario B: IN shows activity, OUT is zero
❌ **Problem:** Audio is being captured but not played back
- **Cause:** Likely a software bug or audio routing issue
- **Fix:** See "Audio Not Playing Back" section below

#### Scenario C: IN is zero, OUT is zero
❌ **Problem:** Microphone is not picking up sound
- **Cause:** Microphone is muted, wrong device, or too quiet
- **Fix:** See "Microphone Issues" section below

## Common Issues & Solutions

### Speaker Issues

**Problem:** Can't hear the beep test or echo output

**Solutions:**
1. **Check volume:**
   - Turn up your system volume
   - Turn up application volume in Windows Volume Mixer
   
2. **Check output device:**
   - Right-click speaker icon in taskbar
   - Select "Open Sound settings"
   - Verify correct output device is selected
   - Try switching to different output device (speakers vs headphones)

3. **Test with headphones:**
   - Plug in headphones
   - Run `python test_speaker.py` again

4. **Check Windows Sound settings:**
   - Press `Win + R`, type `mmsys.cpl`, press Enter
   - Go to "Playback" tab
   - Make sure your speakers/headphones are set as default
   - Right-click device → "Test" to verify it works

### Microphone Issues

**Problem:** IN level stays at zero when speaking

**Solutions:**
1. **Check microphone:**
   - Make sure microphone is connected
   - Check if it's muted (physical mute button)
   
2. **Check Windows microphone settings:**
   - Right-click speaker icon → "Open Sound settings"
   - Scroll to "Input"
   - Select your microphone
   - Click "Test your microphone" and speak
   - Adjust input volume slider

3. **Check microphone permissions:**
   - Go to Settings → Privacy → Microphone
   - Make sure "Allow apps to access your microphone" is ON
   - Make sure Python is allowed

4. **Speak louder:**
   - The app needs clear, loud audio to work well
   - Speak directly into the microphone
   - Get closer to the microphone

### Audio Not Playing Back

**Problem:** IN shows activity but OUT is zero

**Possible causes:**

1. **Buffer not filling:**
   - Wait at least 2 seconds after speaking
   - The delay means you won't hear output immediately

2. **Audio routing issue:**
   - Try running as administrator
   - Close other audio applications
   - Restart the application

3. **Sample rate mismatch:**
   - Some audio devices don't support 44100 Hz
   - Edit `audio_echo.py` and change line 25:
     ```python
     self.RATE = 48000  # Try 48000 instead of 44100
     ```

### Capturing System Audio (Music/Videos)

**Problem:** Want to echo music playing on your computer, not microphone

**Solution:** Enable Stereo Mix (Windows)

1. Right-click speaker icon → "Sound settings"
2. Click "Sound Control Panel" (on the right)
3. Go to "Recording" tab
4. Right-click in empty space → "Show Disabled Devices"
5. Find "Stereo Mix" → Right-click → "Enable"
6. Right-click "Stereo Mix" → "Set as Default Device"
7. Run the echo app again

**Note:** Not all sound cards support Stereo Mix. If you don't see it, you'll need virtual audio cable software.

## Advanced Diagnostics

### Run Full Diagnostic Suite
```bash
python diagnose_audio.py
```

This will:
- List all audio devices
- Test speaker output
- Test microphone input  
- Test echo with monitoring

### List All Audio Devices

Edit `audio_echo.py` and uncomment line 233:
```python
echo.list_audio_devices()
```

This shows all available audio devices and their capabilities.

### Specify Specific Audio Devices

If you have multiple audio devices, you can specify which to use.

Edit `audio_echo.py`, in the `start()` method around line 137, add `input_device_index`:

```python
self.input_stream = self.p.open(
    format=self.FORMAT,
    channels=self.CHANNELS,
    rate=self.RATE,
    input=True,
    input_device_index=0,  # Change this number
    frames_per_buffer=self.CHUNK,
    stream_callback=self.audio_input_callback
)
```

And for output around line 150:
```python
self.output_stream = self.p.open(
    format=self.FORMAT,
    channels=self.CHANNELS,
    rate=self.RATE,
    output=True,
    output_device_index=1,  # Change this number
    frames_per_buffer=self.CHUNK,
    stream_callback=self.audio_output_callback
)
```

## Still Not Working?

If none of the above helps:

1. **Check Python version:** Make sure you're using Python 3.7+
2. **Reinstall PyAudio:**
   ```bash
   pip uninstall pyaudio
   pip install pyaudio
   ```
3. **Try a different computer:** Some audio drivers have compatibility issues
4. **Check for Windows updates:** Audio drivers may need updating

## Getting Help

If you're still stuck, gather this information:
- Output of `python test_speaker.py`
- Output of `python diagnose_audio.py`
- What you see for IN and OUT levels in `audio_echo.py`
- Your Windows version
- Your audio device (speakers/headphones model)
