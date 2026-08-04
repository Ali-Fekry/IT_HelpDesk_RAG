import sounddevice as sd
import numpy as np
import wave

from faster_whisper import WhisperModel


# ============================================================
# CONFIGURATION
# ============================================================

SAMPLE_RATE = 16000

CHANNELS = 1

OUTPUT_FILE = "test_recording.wav"


# ============================================================
# RECORDING BUFFER
# ============================================================

recording = []


# ============================================================
# AUDIO CALLBACK
# ============================================================

def audio_callback(
    indata,
    frames,
    time,
    status
):

    # Check for recording errors
    if status:

        print(
            f"Recording status: {status}"
        )


    # Copy microphone data
    # and store it in the recording list

    recording.append(
        indata.copy()
    )


# ============================================================
# START PROGRAM
# ============================================================

print()

print("=" * 60)

print(
    "MICROPHONE TEST"
)

print("=" * 60)


print()

print(
    "Press ENTER to start recording."
)


input()


# ============================================================
# START MICROPHONE STREAM
# ============================================================

print()

print(
    "🎤 Recording started..."
)

print(
    "Speak now."
)

print(
    "Press ENTER again to stop recording."
)


with sd.InputStream(

    samplerate=SAMPLE_RATE,

    channels=CHANNELS,

    dtype="int16",

    callback=audio_callback

):

    # Wait until user presses ENTER

    input()


# ============================================================
# STOP RECORDING
# ============================================================

print()

print(
    "Recording stopped."
)


# ============================================================
# COMBINE AUDIO CHUNKS
# ============================================================

audio_data = np.concatenate(
    recording,
    axis=0
)


# ============================================================
# SAVE WAV FILE
# ============================================================

with wave.open(
    OUTPUT_FILE,
    "wb"
) as wav_file:

    wav_file.setnchannels(
        CHANNELS
    )

    wav_file.setsampwidth(
        2
    )

    wav_file.setframerate(
        SAMPLE_RATE
    )

    wav_file.writeframes(
        audio_data.tobytes()
    )


print()

print(
    f"Audio saved to: {OUTPUT_FILE}"
)


# ============================================================
# LOAD WHISPER MODEL
# ============================================================

print()

print(
    "Loading Whisper model..."
)


model = WhisperModel(

    "tiny",

    device="cpu",

    compute_type="int8"

)


print(
    "Whisper model loaded successfully."
)


# ============================================================
# TRANSCRIBE AUDIO
# ============================================================

print()

print(
    "Transcribing microphone recording..."
)


segments, info = model.transcribe(

    OUTPUT_FILE

)


# ============================================================
# DISPLAY DETECTED LANGUAGE
# ============================================================

print()

print(
    f"Detected language: "
    f"{info.language}"
)


print(
    f"Language probability: "
    f"{info.language_probability:.2f}"
)


# ============================================================
# DISPLAY TRANSCRIPTION
# ============================================================

print()

print("=" * 60)

print(
    "TRANSCRIPTION:"
)

print("=" * 60)


for segment in segments:

    print(
        segment.text
    )


print()

print("=" * 60)

print(
    "Microphone test completed."
)

print("=" * 60)