import os
import librosa
import scipy
import numpy as np
import soundfile as sf
from band import *
SAMPLE_RATE = 44100

# I should really tidy up this file at some point
# ha just kidding you thought I was a developer with honour? Yeah no


def create_bass_freq(instrument_list):
    audio_segments = []
    for file in instrument_list:
        y, sr = librosa.load(file.path, sr=SAMPLE_RATE)
        audio_segments.append(y)

    # genuinely the first time ive actually used inline for loops
    # this basically stops numpy from dying of heart failure if the audiofiles are even 1ms apart
    # you can congratulate my genius

    max_len = max(len(y) for y in audio_segments)

    mixed_audio = np.zeros(max_len)

    # for loops are slow and bulky but they work so they work
    # shush I dont want to know whether you have something better

    for y in audio_segments:
        y_padded = librosa.util.fix_length(y, size=max_len)
        mixed_audio += y_padded

    sf.write('audiofiles/bass_filter.wav', mixed_audio, SAMPLE_RATE)

    cutoff_hz = 10000

    sos = scipy.signal.butter(N=4, Wn=cutoff_hz, fs=sr, btype='low', output='sos')

    y_bass = scipy.signal.sosfiltfilt(sos, y)
    sf.write('audiofiles/bassfreq_001.wav', y_bass, sr)

    try:
        os.remove("audiofiles/bass_filter.wav")
    except:
        print("couldnt remove bass filter file, maybe it doesnt exist? idk im not a magician")

def get_instruments():
    # n(this depends on the audiofiles being names as [instrument]_[number].wav
    instruments = os.scandir("audiofiles")
    instrument_list = []

    for file in instruments:
        instrument_list.append(file)
    return instrument_list

def get_name(instrument):
    name = instrument.name.split("_")[0].lower()
    instrument_number = instrument.name.split("_")[1].split(".")[0]
    print(f"{name}_{instrument_number}")
    return f"{name}_{instrument_number}"

    # thanks python you made me use numpy
    # hint: this is sarcastic

