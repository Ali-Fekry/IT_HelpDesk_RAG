from pathlib import Path
import wave

from piper import PiperVoice


# Path to the Piper voice model
MODEL_PATH = Path(
    "models/tts/en_US-lessac-medium.onnx"
)


# Load the Piper voice model once
voice = PiperVoice.load(MODEL_PATH)


def text_to_speech(
    text: str,
    output_path: str
) -> str:

    """
    Convert text into speech using Piper TTS.

    Args:
        text: Text to convert into speech.
        output_path: Path where the WAV file will be saved.

    Returns:
        The path of the generated audio file.
    """

    # Open a WAV file
    with wave.open(output_path, "wb") as wav_file:

        # Configure WAV file
        wav_file.setnchannels(1)

        wav_file.setsampwidth(2)

        wav_file.setframerate(
            voice.config.sample_rate
        )

        # Generate speech
        voice.synthesize_wav(
            text,
            wav_file
        )

    return output_path



def text_to_speech_stream(text: str):

    """
    Generate PCM audio from Piper and yield
    the audio in small chunks.
    """

    # Generate audio using Piper
    for audio_chunk in voice.synthesize(text):

        # Get raw PCM bytes
        audio_bytes = (
            audio_chunk.audio_int16_bytes
        )

        # Define chunk size
        chunk_size = 4096

        # Split Piper's audio into
        # smaller chunks
        for i in range(
            0,
            len(audio_bytes),
            chunk_size
        ):

            yield audio_bytes[
                i:i + chunk_size
            ]