from get_files import *
SAMPLE_RATE = 44100

MODE = ["ORCH", "BAND", "CUSTOM"]

# def main() was the first method that sprung to mind to stop this script executing as soon as I imported it, so lets go with it

def s51():
    # Map instruments to speakers using POSITIONS_51
    instrument_list = get_instruments()
    file_to_speaker = {}
    for file in instrument_list:
        key = get_name(file)
        if key in POSITIONS_51:
            file_to_speaker[file.name] = POSITIONS_51[key]
        else:
            file_to_speaker[file.name] = POSITIONS_51.get("other", "B")  # fallback

    for file, speaker in file_to_speaker.items():
        print(f"{file} → {speaker}")

    wav_files = {
        "front_left": None,
        "front_right": None,
        "center": None,
        "lfe": None,
        "left_surround": None,
        "right_surround": None,
    }

    for file_name, speaker in file_to_speaker.items():
        if speaker == "F":
            wav_files["center"] = f"audiofiles/{file_name}"
        elif speaker == "R":
            wav_files["front_right"] = f"audiofiles/{file_name}"
        elif speaker == "BR":
            wav_files["right_surround"] = f"audiofiles/{file_name}"
        elif speaker == "W":
            wav_files["lfe"] = f"audiofiles/{file_name}"
        elif speaker == "BL":
            wav_files["left_surround"] = f"audiofiles/{file_name}"
        elif speaker == "L":
            wav_files["front_left"] = f"audiofiles/{file_name}"
        elif speaker == "B":
            wav_files["left_surround"] = f"audiofiles/{file_name}"
            wav_files["right_surround"] = f"audiofiles/{file_name}"

    loaded_channels = []
    max_len = 0

    # Load channels and determine max_len
    for key in ["front_left","front_right","center","lfe","left_surround","right_surround"]:
        path = wav_files[key]
        if path is not None:
            y, sr = librosa.load(path, sr=SAMPLE_RATE)
            max_len = max(max_len, len(y))
            loaded_channels.append(y)
        else:
            loaded_channels.append(None)

    # Pad all channels to max_len, fill missing with silence
    padded_channels = []
    for y in loaded_channels:
        if y is not None:
            y_padded = librosa.util.fix_length(y, size=max_len)
        else:
            y_padded = np.zeros(max_len)
        padded_channels.append(y_padded)

    # Stack into (samples, channels)
    surround_audio = np.stack(padded_channels, axis=1)

    # Export 5.1 WAV
    sf.write("output/surround_5_1.wav", surround_audio, samplerate=SAMPLE_RATE, subtype='PCM_16')

    print("5.1 surround WAV exported successfully!")