"""
Simple Voice Command AI
-----------------------
Say the wake word ("jarvis"), then a command. Examples:
  "jarvis what time is it"
  "jarvis open youtube"
  "jarvis search python tutorials"
  "jarvis tell me a joke"
  "jarvis explain black holes"   -> answered by Claude (if API key is set)
  "jarvis stop"                  -> quit

Setup:
  pip install -r requirements.txt
  (optional) set ANTHROPIC_API_KEY to enable smart answers
"""

import datetime
import os
import random
import webbrowser

import pyttsx3
import speech_recognition as sr

WAKE_WORD = "jarvis"
LANGUAGE = "en-IN"  # change to "en-US", "hi-IN", etc.

# ---------- Text to speech ----------
engine = pyttsx3.init()
engine.setProperty("rate", 175)


def speak(text: str) -> None:
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


# ---------- Optional: Claude for open-ended questions ----------
def ask_claude(question: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return "I don't know that one. Set an Anthropic API key and I can answer anything."
    try:
        import anthropic

        client = anthropic.Anthropic(api_key=api_key)
        reply = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=300,
            system="You are a voice assistant. Answer in 1-3 short spoken sentences. No markdown.",
            messages=[{"role": "user", "content": question}],
        )
        return reply.content[0].text
    except Exception as e:
        return f"Sorry, I couldn't reach the AI. {e}"


# ---------- Commands ----------
SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "whatsapp": "https://web.whatsapp.com",
}

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I would tell you a UDP joke, but you might not get it.",
    "Why was the pen so strong? It never lost a fight on the last bench.",
]


def handle(command: str) -> bool:
    """Run a command. Returns False when the assistant should quit."""
    command = command.lower().strip()

    if not command:
        speak("Yes? I'm listening.")
    elif any(w in command for w in ("stop", "exit", "quit", "goodbye")):
        speak("Goodbye!")
        return False
    elif "time" in command:
        speak("It's " + datetime.datetime.now().strftime("%I:%M %p"))
    elif "date" in command or "day" in command:
        speak("Today is " + datetime.datetime.now().strftime("%A, %d %B %Y"))
    elif command.startswith("open "):
        name = command[5:].strip()
        url = SITES.get(name, f"https://www.{name.replace(' ', '')}.com")
        speak(f"Opening {name}")
        webbrowser.open(url)
    elif command.startswith("search "):
        query = command[7:].strip()
        speak(f"Searching for {query}")
        webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))
    elif "joke" in command:
        speak(random.choice(JOKES))
    else:
        speak(ask_claude(command))
    return True


# ---------- Listening ----------
recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8


def listen(timeout=5, phrase_limit=8) -> str:
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
            text = recognizer.recognize_google(audio, language=LANGUAGE)
            print(f"You: {text}")
            return text.lower()
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            return ""
        except sr.RequestError:
            speak("My speech service is offline. Check your internet.")
            return ""


def main() -> None:
    speak(f"Voice assistant ready. Say {WAKE_WORD} to wake me up.")
    running = True
    while running:
        heard = listen()
        if WAKE_WORD in heard:
            command = heard.split(WAKE_WORD, 1)[1].strip()
            if not command:  # only the wake word was said
                speak("Yes?")
                command = listen()
            running = handle(command)


if __name__ == "__main__":
    main()
