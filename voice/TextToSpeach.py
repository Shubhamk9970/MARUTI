import os
import io
import wave
import numpy as np
import sounddevice as sd
from piper.voice import PiperVoice

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "en_US-lessac-medium.onnx")

# print("Loading model...")
voice = PiperVoice.load(MODEL_PATH)
# print("Model loaded!")

def speak(text):
    # print(f"Synthesizing: {text}")
    buf = io.BytesIO()

    with wave.open(buf, 'wb') as wav_file:
        voice.synthesize_wav(text, wav_file)

    buf.seek(0)
    with wave.open(buf, 'rb') as wav_file:
        frames = wav_file.readframes(wav_file.getnframes())
        audio = np.frombuffer(frames, dtype=np.int16)

    # print(f"Audio samples: {len(audio)}")
    sd.play(audio, samplerate=voice.config.sample_rate)
    sd.wait()
    # print("Done!")

