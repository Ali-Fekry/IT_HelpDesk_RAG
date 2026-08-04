# ============================================================
# SPEECH-TO-TEXT SERVICE
#
# This module loads Faster-Whisper once and provides
# a reusable function for converting audio files to text.
# ============================================================


# ============================================================
# IMPORTS
# ============================================================

from faster_whisper import WhisperModel


# ============================================================
# LOAD WHISPER MODEL
# ============================================================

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

def transcribe_audio(
    audio_file: str
) -> str:

    """
    Convert an audio file into text.

    Args:
        audio_file:
            Path to the audio file.

    Returns:
        The complete transcription as a string.
    """


    print(
        f"Transcribing audio: {audio_file}"
    )


    # ========================================================
    # RUN WHISPER
    # ========================================================

    segments, info = model.transcribe(
        audio_file
    )


    # ========================================================
    # DISPLAY DETECTED LANGUAGE
    # ========================================================

    print(
        f"Detected language: {info.language}"
    )


    print(
        f"Language probability: "
        f"{info.language_probability:.2f}"
    )


    # ========================================================
    # COLLECT TRANSCRIPTION
    # ========================================================

    transcription_parts = []


    for segment in segments:

        print(
            f"STT: {segment.text}"
        )


        transcription_parts.append(
            segment.text
        )


    # ========================================================
    # COMBINE SEGMENTS
    # ========================================================

    transcription = " ".join(
        transcription_parts
    ).strip()


    print(
        f"Final transcription: {transcription}"
    )


    return transcription