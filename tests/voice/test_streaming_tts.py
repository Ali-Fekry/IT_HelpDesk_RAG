from text_buffer import extract_complete_sentences
from tts import text_to_speech


# Simulated LLM streaming chunks
chunks = [
    "To reset",
    " your Windows password.",
    " First, open",
    " the Windows Settings application.",
]


# Text buffer
buffer = ""

# Counter for generated audio files
audio_counter = 1


# Process each simulated LLM chunk
for chunk in chunks:

    print(f"\nReceived chunk: {chunk}")

    # Add the new chunk to the buffer
    buffer += chunk

    # Extract complete sentences
    sentences, buffer = extract_complete_sentences(buffer)

    # Process each completed sentence
    for sentence in sentences:

        print(
            f"Generating audio for: {sentence}"
        )

        # Create an output filename
        output_file = (
            f"models/tts/sentence_{audio_counter}.wav"
        )

        # Convert the sentence to speech
        text_to_speech(
            text=sentence,
            output_path=output_file
        )

        print(
            f"Audio generated: {output_file}"
        )

        # Increment the counter
        audio_counter += 1


# Handle any remaining text after streaming ends
if buffer.strip():

    print(
        f"Generating audio for remaining text: {buffer}"
    )

    output_file = (
        f"models/tts/sentence_{audio_counter}.wav"
    )

    text_to_speech(
        text=buffer,
        output_path=output_file
    )

    print(
        f"Audio generated: {output_file}"
    )