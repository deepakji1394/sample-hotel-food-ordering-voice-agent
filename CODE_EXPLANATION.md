# LiveKit Voice Agent Code Explanation

## Overview
This is a voice AI assistant built using LiveKit Agents framework. The agent can listen to speech, process it with AI, and respond with synthesized speech in real-time.

## Architecture: STT-LLM-TTS Pipeline

The code uses a **Speech-to-Text (STT) → Large Language Model (LLM) → Text-to-Speech (TTS)** pipeline:

```
User Speech → STT → Text → LLM → Response Text → TTS → Agent Speech
```

## Code Breakdown

### 1. Imports and Dependencies

```python
from dotenv import load_dotenv
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    openai,           # OpenAI LLM integration
    cartesia,         # Cartesia TTS integration  
    deepgram,         # Deepgram STT integration
    noise_cancellation, # Noise cancellation plugin
    silero,           # Voice Activity Detection (VAD)
)
from livekit.plugins.turn_detector.multilingual import MultilingualModel
```

**What each import does:**
- `dotenv`: Loads environment variables from `.env.local` file
- `livekit.agents`: Core LiveKit agents framework
- `AgentSession`: Manages the conversation session
- `Agent`: Base class for AI agents
- `RoomInputOptions`: Configuration for audio input processing
- Plugin imports: Integrations with different AI services

### 2. Environment Setup

```python
load_dotenv(".env.local")
```

Loads API keys and configuration from `.env.local` file. This file should contain:
```
DEEPGRAM_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here  
CARTESIA_API_KEY=your_key_here
LIVEKIT_API_KEY=your_key_here
LIVEKIT_API_SECRET=your_secret_here
LIVEKIT_URL=your_url_here
```

### 3. Assistant Class

```python
class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="You are a helpful voice AI assistant.")
```

**Purpose:** Defines the AI agent's personality and behavior
- Inherits from `Agent` base class
- Sets system instructions that guide the AI's responses
- This is where you can customize the agent's personality, knowledge, or behavior

### 4. Main Entry Point Function

```python
async def entrypoint(ctx: agents.JobContext):
```

This is the main function that runs when the agent starts. It's called by the LiveKit framework.

### 5. Agent Session Configuration

```python
session = AgentSession(
    stt=deepgram.STT(model="nova-3", language="multi"),
    llm=openai.LLM(model="gpt-4o-mini"),
    tts=cartesia.TTS(model="sonic-2", voice="f786b574-daa5-4673-aa0c-cbe3e8534c02"),
    vad=silero.VAD.load(),
    turn_detection=MultilingualModel(),
)
```

**Each component explained:**

#### Speech-to-Text (STT)
```python
stt=deepgram.STT(model="nova-3", language="multi")
```
- **Provider:** Deepgram
- **Model:** nova-3 (latest, most accurate)
- **Language:** multi (supports multiple languages)
- **Function:** Converts user's speech to text

#### Large Language Model (LLM)
```python
llm=openai.LLM(model="gpt-4o-mini")
```
- **Provider:** OpenAI
- **Model:** gpt-4o-mini (fast, cost-effective)
- **Function:** Processes text and generates intelligent responses

#### Text-to-Speech (TTS)
```python
tts=cartesia.TTS(model="sonic-2", voice="f786b574-daa5-4673-aa0c-cbe3e8534c02")
```
- **Provider:** Cartesia
- **Model:** sonic-2 (high-quality voice synthesis)
- **Voice ID:** Specific voice configuration
- **Function:** Converts AI responses to natural-sounding speech

#### Voice Activity Detection (VAD)
```python
vad=silero.VAD.load()
```
- **Provider:** Silero
- **Function:** Detects when user starts/stops speaking
- **Purpose:** Prevents the agent from interrupting the user

#### Turn Detection
```python
turn_detection=MultilingualModel()
```
- **Function:** Determines when it's the agent's turn to speak
- **Purpose:** Manages conversation flow and prevents overlapping speech

### 6. Session Initialization

```python
await session.start(
    room=ctx.room,
    agent=Assistant(),
    room_input_options=RoomInputOptions(
        noise_cancellation=noise_cancellation.BVC(),
    ),
)
```

**What happens here:**
- Connects the agent to a LiveKit room (virtual meeting space)
- Initializes the Assistant agent
- Enables noise cancellation for better audio quality
- `BVC()` = Best Voice Cancellation algorithm

### 7. Initial Greeting

```python
await session.generate_reply(
    instructions="Greet the user and offer your assistance."
)
```

Makes the agent speak an initial greeting when the session starts.

### 8. CLI Runner

```python
if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
```

**Purpose:** Makes the script runnable from command line
- `entrypoint_fnc=entrypoint`: Tells LiveKit which function to run
- Enables different modes: `console`, `dev`, `start`

## How It All Works Together

1. **User speaks** → Microphone captures audio
2. **Noise cancellation** → Removes background noise
3. **VAD detects speech** → Knows when user is talking
4. **STT converts speech to text** → "Hello, how are you?"
5. **LLM processes text** → Generates response: "I'm doing well, thank you!"
6. **Turn detection** → Determines it's agent's turn to speak
7. **TTS converts text to speech** → Agent speaks the response
8. **Cycle repeats** → Continuous conversation

## Running the Agent

### Console Mode (Local Testing)
```bash
uv run agent.py console
```
- Runs locally in your terminal
- Good for testing and development

### Development Mode (LiveKit Cloud)
```bash
uv run agent.py dev
```
- Connects to LiveKit Cloud
- Accessible from anywhere via web browser
- Good for testing with others

### Production Mode
```bash
uv run agent.py start
```
- Production deployment
- Handles multiple users simultaneously

## Customization Options

### Change AI Personality
```python
class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="You are a professional customer service agent specializing in technical support.")
```

### Use Different Models
```python
# Different STT model
stt=deepgram.STT(model="nova-2", language="en")

# Different LLM
llm=openai.LLM(model="gpt-4")

# Different TTS voice
tts=cartesia.TTS(model="sonic-2", voice="different-voice-id")
```

### Add Custom Behavior
```python
class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="You are a helpful voice AI assistant.")
    
    async def on_user_speech(self, text: str):
        # Custom logic when user speaks
        print(f"User said: {text}")
```

## Troubleshooting

### Common Issues:
1. **API Quota Exceeded**: Check your OpenAI/Deepgram/Cartesia account billing
2. **No Audio**: Ensure microphone permissions are granted
3. **Poor Quality**: Check internet connection and audio device
4. **Model Download**: Run `uv run agent.py download-files` first

### Environment Variables:
Make sure `.env.local` contains all required API keys:
- `DEEPGRAM_API_KEY`
- `OPENAI_API_KEY` 
- `CARTESIA_API_KEY`
- `LIVEKIT_API_KEY`
- `LIVEKIT_API_SECRET`
- `LIVEKIT_URL`

## Next Steps

1. **Get API Keys**: Sign up for Deepgram, OpenAI, and Cartesia accounts
2. **Create .env.local**: Add your API keys to the environment file
3. **Test Locally**: Run `uv run agent.py console`
4. **Deploy**: Use `uv run agent.py dev` for cloud testing
5. **Customize**: Modify the Assistant class for your specific use case

This voice agent can be integrated into web apps, mobile apps, or telephony systems for real-world applications!
