## in this file maximum code is AI generated so dont tuch it or modify only if you know how to process audio
from pywhispercpp.model import Model 
import pyaudio
import numpy as np

## this does not uses GPU
#from faster_whisper import WhisperModel ## this will use gpu

def record_audio_array(duration, rate=16000):
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1

    p = pyaudio.PyAudio()

    stream = p.open(format=format,
                    channels=channels,
                    rate=rate,
                    input=True,
                    frames_per_buffer=chunk)

    print("🎤 Recording...")

    frames = []

    for _ in range(0, int(rate / chunk * duration)):
        data = stream.read(chunk)
        frames.append(np.frombuffer(data, dtype=np.int16))

    print("✅ Done")

    stream.stop_stream()
    stream.close()
    p.terminate()

    audio = np.concatenate(frames)

    # Normalize to float32 (-1 to 1)
    audio = audio.astype(np.float32) / 32768.0

    return audio

## https://huggingface.co/ggerganov/whisper.cpp -- for wisper models


model = Model("base", models_dir="./models") 
#----- this uses CPU for gpu using 
# "large-v3" is the best to do multi language but i am going with "base" beasue its fast in my device  fi you have better device then go with large-v3

def transcribe_array(audio):
    segments = model.transcribe(
    audio,
    translate=False, 
    )
    
    text = ""
    for seg in segments:
        text += seg.text

    return text.strip()

#---------------------------------------------------------------------
#----------------------------------------------------------------------
# model = WhisperModel("base", device="cuda", compute_type="float16")
# def transcribe_array(audio):
#     segments, info = model.transcribe(
#         audio,
#         task="transcribe"
#     )
    
#     text = ""
#     for seg in segments:
#         text += seg.text

#     return text.strip()

#---------------------------------------------------------------------
#----------------------------------------------------------------------





# this is what we will call in our langgraph
def stt(duration):
    """ this helps us to convert speach into text
    just call this function and it will return the text it listned
    Args: for how much time it must listen
    Return: things it listend as a string
    """
    audio = record_audio_array(duration=duration)
    transcript = transcribe_array(audio)
    return transcript


if __name__ == "__main__":
    text = stt(5)   # record for 5 seconds
    print("You :", text)
