# Jarvis Voice Assistant

A Python voice assistant that wakes on a keyword, understands spoken commands and replies out loud. Questions it doesn't know are answered by the Claude API.

<!-- Add a screenshot or a short demo GIF here, for example: -->
<!-- ![Demo](demo.gif) -->

## Features

- Wake word detection (default: "jarvis")
- Speech-to-text using Google's speech recognition (`en-IN` by default)
- Spoken replies using offline text-to-speech (pyttsx3)
- Built-in commands:
  - Time and date
  - Open websites (YouTube, Google, Gmail, GitHub, WhatsApp, or any `.com`)
  - Google search
  - Jokes
- Open-ended questions answered by Claude (optional, needs an API key)
- Say "stop" or "goodbye" to quit

## Example commands

```
"Jarvis, what time is it?"
"Jarvis, open YouTube"
"Jarvis, search python tutorials"
"Jarvis, tell me a joke"
"Jarvis, explain black holes"
"Jarvis, stop"
```

## Tech stack

Python, SpeechRecognition, PyAudio, pyttsx3, Anthropic API

## Setup

Requires Python 3.11 or 3.12 and a working microphone. PyAudio may fail to install on newer Python versions.

```bash
git clone https://github.com/Jasvir-D/jarvis-voice-assistant.git
cd jarvis-voice-assistant
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
python voice_assistant.py
```

### Optional: enable Claude answers

Get an API key from console.anthropic.com and set it before running:

```powershell
$env:ANTHROPIC_API_KEY="your-key-here"
```

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

Without a key, the assistant still handles all built-in commands.

## Configuration

At the top of `voice_assistant.py`:

- `WAKE_WORD`: change the word that wakes the assistant
- `LANGUAGE`: set to `en-US`, `hi-IN`, etc.
- `SITES`: add your own website shortcuts

## Troubleshooting

- **PyAudio fails to install:** use Python 3.11 or 3.12.
- **Not hearing you:** check Windows Settings > Privacy > Microphone and your default input device.
- **Wake word not caught:** try a word that is easier to recognise, such as "computer".
- **"Speech service is offline":** speech recognition needs an internet connection.

## Roadmap

- Weather and reminders
- Music control
- Offline recognition with Vosk or Whisper
- Hindi voice commands

## Author

Jasvir Singh · [GitHub](https://github.com/Jasvir-D)
