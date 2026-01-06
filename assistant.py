import pyttsx3
import speech_recognition as sr
from datetime import datetime
import webbrowser
import pyautogui
import time

def speak(text):
    # print("Inside speak")
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said: ", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio")
        return ""
    except sr.RequestError:
        print("Could not request results from Google")
        return ""

def tell_time():
    now = datetime.now()
    current_time = now.strftime("%I:%M %p")
    speak(f"The time is {current_time}")

def tell_date():
    today = datetime.now()
    current_date = today.strftime("%d %B %Y")
    speak(f"Today's datea is {current_date}")

def search_web(command):
    search_query = command.replace("search","").strip()
    if search_query:
        speak(f"Searching for {search_query}")
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
    else:
        speak("What should I search for?")

def open_any_app(command):
    app_name = command.replace("open","").strip()

    if app_name == "":
        speak("Please tell me the application name.")
        return
    
    speak(f"Opening {app_name}")

    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write(app_name, interval=0.1)
    time.sleep(0.3)
    pyautogui.press("enter")


# ----------------Main Function-----------------
speak("Hello! I am Jarvis")

while True:
    command = listen()
    # print("*"+command+"*")
    # speak(command)
    if command == "":
        continue
    elif "exit" in command or "stop" in command:
        speak("Goodbye! have a nice day.")
        break
    elif "hello" in command:
        speak("Hii! How can I help you?")
    elif "how are you" in command:
        speak("I am doing great. Thank you for asking.")
    elif "time" in command:
        tell_time()
    elif "date" in command:
        tell_date()
    elif "search" in command:
        search_web(command)
    elif "open" in command:
        open_any_app(command)
    elif "change tab" in command:
        pyautogui.hotkey("alt","tab")
    else:
        speak("Sorry, I did not understand that.")