from tts import text_to_speech


# Text that we want Piper to speak
text = "Hello, this is the IT Help Desk Assistant. Your RAG system is now able to generate voice responses."


# Path where the audio will be saved
output_path = "models/tts/test_function.wav"


# Generate the audio
result = text_to_speech(text, output_path)


print("Audio generated successfully!")
print(f"Audio file: {result}")