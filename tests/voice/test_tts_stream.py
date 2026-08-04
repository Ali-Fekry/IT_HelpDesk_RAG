from tts import text_to_speech_stream


sentence = (
    "To reset your Windows password, "
    "open the Windows Settings application."
)


print("Starting Piper TTS streaming...")


# Receive audio chunks from Piper
for audio_chunk in text_to_speech_stream(sentence):

    print(
        f"Received audio chunk: "
        f"{len(audio_chunk)} bytes"
    )


print("Piper streaming completed.")