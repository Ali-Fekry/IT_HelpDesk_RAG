from tts import text_to_speech


# Test sentence
sentence = "To reset your Windows password, open the Windows Settings application."


# Output audio file
output_file = "models/tts/test_sentence.wav"


# Generate speech
text_to_speech(
    text=sentence,
    output_path=output_file
)


print(f"Audio generated successfully: {output_file}")