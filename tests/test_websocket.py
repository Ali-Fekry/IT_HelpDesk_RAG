import asyncio
import websockets


async def test_websocket():

    # Connect to the FastAPI WebSocket endpoint
    uri = "ws://127.0.0.1:8000/ws/voice"

    async with websockets.connect(uri) as websocket:

        # Receive the welcome message
        message = await websocket.recv()

        print("Server:", message)

        # Ask the user to enter a question
        question = input("\nYou: ")

        # Send the question to the server
        await websocket.send(question)

        print("\nAssistant: ", end="", flush=True)

        # Receive streamed response chunks
        while True:

            # Receive the next chunk
            response = await websocket.recv()

            # Check if the response is finished
            if response == "[END]":
                break

            # Print each chunk immediately
            print(response, end="", flush=True)

        print("\n")


# Run the asynchronous WebSocket client
asyncio.run(test_websocket())