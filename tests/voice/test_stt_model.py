from src.stt import transcribe_audio


audio_file = "test_audio.wav"


question = transcribe_audio(
    audio_file
)


print(
    "\nFinal transcription:"
)


print(
    question
)