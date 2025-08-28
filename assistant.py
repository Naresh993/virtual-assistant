import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import requests
# import wikipedia

# Initialize TTS
engine = pyttsx3.init()
engine.setProperty('rate', 175)

def speak(text):
    print("🤖 Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Listen for commands
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = listener.listen(source)
    try:
        command = listener.recognize_google(audio)
        command = command.lower()
        print("👉 You said:", command)
        return command
    except:
        return ""


# Assistant main logic
def run_assistant():
    command = take_command()

    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + time)

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"Searching Google for {query}")
            webbrowser.open(url)
        else:
            speak("Please say what you want me to search for.")

    # elif "wikipedia" in command:
    #     query = command.replace("wikipedia", "").strip()
    #     try:
    #         result = wikipedia.summary(query, sentences=2)
    #         speak("According to Wikipedia: " + result)
    #     except:
    #         speak("Sorry, I couldn't find that on Wikipedia.")

    
  

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("I can answer questions, open apps, search the web, or give you news and weather.")

# Run
speak("Hello, I am your Assistant. How can I help you?")
while True:
    run_assistant()
