import asyncio
import wave

import websockets


# Piper audio configuration
SAMPLE_RATE = 22050
CHANNELS = 1
SAMPLE_WIDTH = 2


async def test_voice_websocket():

    uri = "ws://127.0.0.1:8000/ws/voice"

    async with websockets.connect(uri) as websocket:

        print(
            "Connected to Voice WebSocket!"
        )

        # Send question
        question = (
            "How do I reset my Windows password?"
        )

        await websocket.send(question)

        print(
            f"Question sent: {question}"
        )

        # Store audio
        audio_data = bytearray()

        # Store streamed text
        text_response = ""

        while True:

            # Receive message
            message = await websocket.recv()

            # ---------------------------------------------
            # BINARY MESSAGE = AUDIO
            # ---------------------------------------------

            if isinstance(message, bytes):

                print(
                    f"[AUDIO] "
                    f"{len(message)} bytes"
                )

                audio_data.extend(
                    message
                )

            # ---------------------------------------------
            # TEXT MESSAGE
            # ---------------------------------------------

            else:

                # Check for end of response
                if message == "[RESPONSE_END]":

                    print(
                        "\nResponse completed."
                    )

                    break

                # Otherwise it is an LLM text chunk
                else:

                    print(
                        message,
                        end="",
                        flush=True
                    )

                    text_response += message

        print(
            "\n\nFinal text response:"
        )

        print(
            text_response
        )

        # ---------------------------------------------
        # SAVE RECEIVED PCM AS WAV
        # ---------------------------------------------

        with wave.open(
            "received_stream.wav",
            "wb"
        ) as wav_file:

            wav_file.setnchannels(
                CHANNELS
            )

            wav_file.setsampwidth(
                SAMPLE_WIDTH
            )

            wav_file.setframerate(
                SAMPLE_RATE
            )

            wav_file.writeframes(
                audio_data
            )

        print(
            "\nAudio saved to:"
        )

        print(
            "received_stream.wav"
        )


if __name__ == "__main__":

    asyncio.run(
        test_voice_websocket()
    )