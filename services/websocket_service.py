# ============================================================
# WEBSOCKET VOICE SERVICE
# This module handles the real-time text + voice

# WebSocket pipeline:

# INPUT: User Question
#       |
#       +----------------------+
#       |                      |
#       v                      v
#   Text Input            Voice Input
#       |                      |
#       |                 Audio Bytes
#       |                      |
#       |                 Faster-Whisper
#       |                      |
#       +----------+-----------+
#                  |
#                  v
#              Question Text
#                  |
#                  v
#             RAG Retrieval
#                  |
#                  v
#             LLM Streaming
#                  |
#                  v
#           Complete Sentence
#                  |
#                  v
#               Piper TTS
#                  |
#                  v
#            First Audio Chunk
#                  |
#                  +----------------------+
#                  |                      |
#                  v                      v
#              Audio Sent            Text Sent
#                  |                      |
#                  +----------+-----------+
#                             |
#                             v
#                          Browser

# IMPORTANT: Text is NOT sent immediately when the LLM generates tokens.
# Instead:
# 1. LLM generates a complete sentence.
# 2. Piper starts generating audio.
# 3. The first audio chunk is generated.
# 4. The first audio chunk is sent to the browser.
# 5. The sentence text is then sent to the browser.
# This prevents text from appearing before the
# corresponding voice response starts.

#==============================================

# FastAPI WebSocket classes
from fastapi import WebSocket, WebSocketDisconnect
# Used for asynchronous tasks and queues
import asyncio
# Used to create temporary audio files
import tempfile
# Used to delete temporary audio files
import os
# Import RAG components
from RAG.retriever import get_retriever
from src.llm import get_llm
# Import prompt template
from RAG.prompt_builder import PROMPT_TEMPLATE
# Import streaming TTS
from voice.tts import text_to_speech_stream
# Import sentence detection
from src.text_buffer import extract_complete_sentences
# Import Speech-to-Text
from voice.stt import transcribe_audio

# ============================================================
# INITIALIZE RAG COMPONENTS
# ============================================================
# Load retriever once when this module is initialized
retriever = get_retriever()
# Load LLM once when this module is initialized
llm = get_llm()

# ============================================================
# MAIN WEBSOCKET HANDLER
# ============================================================
async def handle_voice_websocket(websocket: WebSocket):
    # ACCEPT WEBSOCKET CONNECTION
    await websocket.accept()
    print("Voice WebSocket connected.")
    try:
        # KEEP CONNECTION ALIVE
        # Allows the same WebSocket connection to receive multiple questions.
        while True:
            # RECEIVE USER INPUT
            # The WebSocket can receive two types of input:
            # 1. TEXT: User typed the question.
            # 2. BINARY AUDIO: User recorded the question using microphone.
            # After this section, both input types become the same "question" string.
            message = (await websocket.receive())

            # INITIALIZE QUESTION
            question = None

            # HANDLE TEXT INPUT
            if (message.get("text") is not None):
                # USER TYPED THE QUESTION
                question = (message["text"].strip())
                print(f"Received text question: "f"{question}")

            # HANDLE AUDIO INPUT
            elif (message.get("bytes") is not None):
            # GET RECEIVED AUDIO BYTES
                # =============================================
                audio_bytes = (message["bytes"])
                print(f"Received audio: "f"{len(audio_bytes)} bytes")

                # CREATE TEMPORARY AUDIO FILE
                # delete=False is required because the file must remain available while Whisper reads it.
                temporary_audio_file = (tempfile.NamedTemporaryFile(suffix=".wav", delete=False))

                # GET TEMPORARY FILE PATH
                temporary_audio_path = (temporary_audio_file.name)
                try:
                    # WRITE AUDIO BYTES TO FILE
                    temporary_audio_file.write(audio_bytes)

                    # CLOSE FILE
                    # Faster-Whisper needs to access the file, so we close it before transcription.
                    temporary_audio_file.close()
                    print("Transcribing received audio...")

                    # SPEECH-TO-TEXT
                    question = (transcribe_audio(temporary_audio_path))

                    # CLEAN TRANSCRIPTION
                    question = (question.strip())
                    print(f"Transcribed question: "f"{question}")

                finally:
                    # DELETE TEMPORARY AUDIO FILE
                    if os.path.exists(temporary_audio_path):
                        os.remove(temporary_audio_path)

            # HANDLE UNKNOWN MESSAGE TYPE
            else:
                print("Received unsupported ""WebSocket message.")

            # VALIDATE QUESTION
            if not question:
                print("No valid question received.")
                continue

            # DISPLAY FINAL QUESTION
            # At this point, it does not matter whether the question originally came from:
            # - Text input
            # - Voice input
            # Both are now plain text.
            print(f"Final question sent to RAG: "f"{question}")

            # RETRIEVE RELEVANT DOCUMENTS
            results = retriever.invoke(question)

            # BUILD RAG CONTEXT
            context = "\n\n".join([doc.page_content for doc in results])

            # BUILD FINAL PROMPT
            prompt = PROMPT_TEMPLATE.format(context=context, question=question,)

            # CREATE SENTENCE QUEUE
            # The LLM producer places complete sentences here.
            # The TTS producer consumes them independently.
            # This allows:
            # LLM -> Sentence 1 -> Piper
            # while the LLM continues generating:
            # LLM -> Sentence 2
            # Text is held until the first audio chunk of the corresponding sentence is ready.
            sentence_queue = (asyncio.Queue())

            # LLM PRODUCER
            # Responsibilities:
            # 1. Stream LLM tokens
            # 2. Build complete sentences
            # 3. Put complete sentences into TTS queue
            # Text is NOT sent directly to the browser.
            async def llm_producer():
                # BUFFER FOR STREAMED TOKENS
                buffer = ""

                # SENTINEL OBJECT Used to indicate that the LLM stream is finished.
                LLM_END = object()

                # CREATE LLM STREAM
                def create_llm_stream():
                    return llm.stream(prompt)

                # STORE LLM STREAM
                llm_stream = (await asyncio.to_thread(create_llm_stream))

                # FUNCTION TO GET NEXT LLM CHUNK
                # next() is synchronous, so it is executed inside a worker thread.
                def get_next_chunk():
                    try:
                        return next(llm_stream)
                    except StopIteration:
                        return LLM_END
                try:
                    # CONTINUE READING LLM TOKENS
                    while True:
                        # GET NEXT LLM CHUNK
                        chunk = (await asyncio.to_thread(get_next_chunk))

                        # CHECK IF LLM FINISHED
                        if chunk is LLM_END:
                            break

                        # GET TEXT FROM LLM CHUNK
                        text = (chunk.content)

                        # IGNORE EMPTY CHUNKS
                        if not text:
                            continue

                        # ADD TOKEN TO BUFFER
                        buffer += text
                        print(f"TEXT TOKEN: "f"{text}")

                        # EXTRACT COMPLETE SENTENCES
                        sentences, buffer = (extract_complete_sentences(buffer))

                        # SEND COMPLETED SENTENCES TO TTS QUEUE
                        for sentence in sentences:
                            print(f"TTS QUEUE: "f"{sentence}")
                            await sentence_queue.put(sentence)

                    # PROCESS REMAINING TEXT
                    if buffer.strip():
                        print(f"TTS QUEUE: "f"{buffer}")
                        await sentence_queue.put(buffer)

                finally:
                    # SIGNAL TTS PRODUCER
                    # None means the LLM has finished generating.
                    await sentence_queue.put(None)

            # TTS PRODUCER
            # For every sentence:
            # 1. Piper generates audio
            # 2. First audio chunk is received
            # 3. First audio chunk is sent
            # 4. Sentence text is sent
            # 5. Remaining audio chunks continue streaming
            async def tts_producer():
                while True:
                    # WAIT FOR NEXT COMPLETE SENTENCE
                    sentence = (await sentence_queue.get())

                    # CHECK END SIGNAL
                    if sentence is None:
                        sentence_queue.task_done()
                        break

                    print(f"PIPER START: "f"{sentence}")

                    # CREATE PIPER AUDIO GENERATOR
                    def generate_audio():
                        return text_to_speech_stream(sentence)

                    # GET PIPER AUDIO GENERATOR
                    audio_generator = (await asyncio.to_thread(generate_audio))

                    # TRACK FIRST AUDIO CHUNK
                    first_audio_chunk = True

                    # PROCESS PIPER AUDIO CHUNKS
                    for audio_chunk in audio_generator:
                        print(f"PIPER AUDIO: "f"{len(audio_chunk)} bytes")

                        # SEND AUDIO CHUNK
                        await websocket.send_bytes(audio_chunk)
                        print("AUDIO SENT")

                        # SEND TEXT AFTER FIRST AUDIO CHUNK
                        if first_audio_chunk:
                            await websocket.send_text(sentence)
                            print(f"TEXT SENT AFTER AUDIO: "f"{sentence}")
                            first_audio_chunk = False

                    # SAFETY FALLBACK
                    # If Piper produces no audio, still send the sentence text.
                    if first_audio_chunk:
                        print("WARNING: Piper produced ""no audio.")
                        await websocket.send_text(sentence)
                        print(f"TEXT SENT WITHOUT AUDIO: "f"{sentence}")

                    # MARK SENTENCE AS PROCESSED
                    sentence_queue.task_done()

            # START LLM TASK
            llm_task = asyncio.create_task(llm_producer())

            # START TTS TASK
            tts_task = asyncio.create_task(tts_producer())

            # WAIT FOR LLM TO FINISH
            await llm_task

            # WAIT FOR TTS TO FINISH
            await tts_task

            # SEND RESPONSE END SIGNAL
            await websocket.send_text("[RESPONSE_END]")
            print("Response completed.")

    # HANDLE CLIENT DISCONNECT
    except WebSocketDisconnect:
        print("Voice WebSocket disconnected.")