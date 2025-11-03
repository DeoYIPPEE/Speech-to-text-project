import pyaudio
import wave
import time
from pynput.keyboard import Key, Listener

active = True

def stop(key):
    global active
    if key == Key.f10: active = not active

#keyboard.add_hotkey("f6", stop, args=[active])

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000

p = pyaudio.PyAudio()

stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

print("Starting recording in 3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)
print("Speak!")
time.sleep(0.2)
frames = []
listener = Listener(on_release = stop)

listener.start()
#TODO: Change this to a "while True:" and stop recording when you hit some key
while active:
    data = stream.read(CHUNK)
    frames.append(data)

print("Recording stopped.")

stream.stop_stream()
stream.close()
p.terminate()

wf = wave.open("output.wav", "wb")
wf.setnchannels(CHANNELS)
wf.setsampwidth(p.get_sample_size(FORMAT))
wf.setframerate(RATE)
wf.writeframes(b''.join(frames))
wf.close()

listener.stop()