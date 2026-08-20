import os
import signal
from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# Load environment variables
load_dotenv()

agent_id = os.getenv("AGENT_ID")
api_key = os.getenv("ELEVENLABS_API_KEY")

# Create ElevenLabs client
elevenlabs = ElevenLabs(api_key=api_key)


# Callback for user speech
def on_user_transcript(transcript):
    print(f"User: {transcript}")

    exit_words = [
        "bye",
        "goodbye",
        "exit",
        "quit",
        "end conversation",
        "stop conversation"
    ]

    if any(word in transcript.lower() for word in exit_words):
        print("Ending session...")
        conversation.end_session()


# Callback for agent response
def on_agent_response(response):
    print(f"Agent: {response}")


# Create conversation
conversation = Conversation(
    elevenlabs,
    agent_id,

    # Authenticate if API key is provided
    requires_auth=bool(api_key),

    # Default microphone & speaker
    audio_interface=DefaultAudioInterface(),

    # Callbacks
    callback_agent_response=on_agent_response,
    callback_agent_response_correction=lambda original, corrected: print(
        f"Agent: {original} -> {corrected}"
    ),
    callback_user_transcript=on_user_transcript,

    # Optional callbacks
    # callback_latency_measurement=lambda latency: print(f"Latency: {latency}ms"),
    # callback_audio_alignment=lambda alignment: print(f"Alignment: {alignment.chars}"),
)

# Start conversation
conversation.start_session()

# Allow Ctrl+C to end the session cleanly
signal.signal(
    signal.SIGINT,
    lambda sig, frame: conversation.end_session()
)

# Wait until the session ends
conversation_id = conversation.wait_for_session_end()

print(f"Conversation ID: {conversation_id}")
print("Conversation ended successfully.")