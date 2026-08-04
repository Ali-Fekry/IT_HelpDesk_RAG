from text_buffer import extract_complete_sentences


buffer = ""

chunks = [
    "To reset",
    " your Windows password.",
    " First, open",
    " Settings.",
]


for chunk in chunks:

    # Add new chunk to buffer
    buffer += chunk

    # Extract complete sentences
    sentences, buffer = extract_complete_sentences(buffer)

    # Print completed sentences
    for sentence in sentences:
        print("COMPLETE SENTENCE:", sentence)

    print("CURRENT BUFFER:", buffer)