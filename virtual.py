import speech_recognition as srk
import pyttsx3
import datetime as dt
import webbrowser as web
import os
import random
import time
import wikipedia as wiki
import topics  # Ensure your topics library is properly implemented
import pywhatkit as yp  # Use pywhatkit to play song on YouTube
import warnings

# Suppress the specific warning about BeautifulSoup parser
warnings.filterwarnings("ignore", category=UserWarning, message=".*GuessedAtParserWarning.*")

engine = pyttsx3.init()
engine.setProperty('rate', 190)
engine.setProperty('volume', 1)

INACTIVITY_TIMEOUT = 59
last_active_time = time.time()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = srk.Recognizer()
    mice = srk.Microphone()

    with mice as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {command}")
        return command.lower()
    except srk.UnknownValueError:
        print("Could not understand the audio")
        return None
    except srk.RequestError:
        speak("Sorry, I'm having trouble connecting to the service. Please check your internet connection.")
        print("Error with speech recognition service")
        return None

def handle_command(command):
    global last_active_time
    if command:
        last_active_time = time.time()

        if "hello" in command or "hi" in command:
            speak("Hello! How can I assist you today?")

        elif "time" in command:
            current_time = dt.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {current_time}.")

        elif "date" in command:
            today = dt.datetime.now().strftime("%Y-%m-%d")
            speak(f"Today's date is {today}.")

        elif "what is" in command or "who is" in command or "where is" in command or "why" in command:
            query = command.replace("search", "").replace("what is", "").strip()
            if not query:
                speak("What would you like me to search for?")
                query = listen()
                if not query:
                    speak("Sorry, I didn't catch that.")
                    return
            try:
                summary = wiki.summary(query, sentences=2)
                print(f"Answer: {summary}")
                speak(summary)
            except Exception:
                msg = f"Sorry, I couldn't find a summary for {query}."
                print(msg)
                speak(msg)

        elif "search" in command:
            query = command.replace("search", "").strip()
            url = f"https://www.google.com/search?q={query}"
            web.open(url)
            speak(f"Searching for {query} on Google.")

        elif "play" in command :
            song = command.replace("play song", "").strip()
            yp.playonyt(song)  # YouTube
            speak(f"Playing {song} on YouTube.")

        elif "shutdown" in command:
            speak("Shutting down the system.")
            os.system("shutdown /s /t 1")

        elif "restart" in command:
            speak("Restarting the system.")
            os.system("shutdown /r /t 1")

        elif "log off" in command:
            speak("Logging off")
            os.system("shutdown /l")

        elif "open notepad" in command:
            os.system("notepad")
            speak("Opening Notepad.")

        elif "open calculator" in command:
            os.system("calc")
            speak("Opening Calculator.")

        elif "open file explorer" in command:
            os.system("explorer")
            speak("Opening File Explorer.")

        elif "ip address" in command:
            os.system("ipconfig")
            speak("Here is your IP configuration.")

        elif "system information" in command:
            os.system("systeminfo")
            speak("Fetching system information.")

        elif "open google" in command:
            web.open("https://www.google.com")
            speak("Opening Google.")

        elif "open youtube" in command:
            web.open("https://www.youtube.com")
            speak("Opening YouTube.")

        elif "create folder" in command:
            folder_name = "NewFolder"
            os.makedirs(folder_name, exist_ok=True)
            speak(f"Folder named {folder_name} has been created.")

        elif "delete folder" in command:
            folder_name = "NewFolder"
            if os.path.exists(folder_name):
                os.rmdir(folder_name)
                speak(f"Folder named {folder_name} has been deleted.")
            else:
                speak(f"Folder named {folder_name} does not exist.")

        elif "mute volume" in command:
            os.system("nircmd.exe mutesysvolume 1")
            speak("Volume muted.")

        elif "unmute volume" in command:
            os.system("nircmd.exe mutesysvolume 0")
            speak("Volume unmuted.")

        elif "increase volume" in command:
            os.system("nircmd.exe changesysvolume 5000")
            speak("Volume increased.")

        elif "decrease volume" in command:
            os.system("nircmd.exe changesysvolume -5000")
            speak("Volume decreased.")

        elif "open downloads" in command:
            downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
            os.startfile(downloads_path)
            speak("Opening Downloads folder.")

        elif "open desktop" in command:
            desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
            os.startfile(desktop_path)
            speak("Opening Desktop folder.")

        elif "close notepad" in command:
            os.system("taskkill /f /im notepad.exe")
            speak("Notepad has been closed.")

        elif "how are you" in command:
            speak("I'm doing great! How about you?")

        elif "topic is" in command:
            topic = command.replace("topic is", "").strip()
            topic_response = topics.get_topic_description(topic)
            if topic_response:
                speak(topic_response)
            else:
                speak(f"Sorry, I don't have information on the topic '{topic}'.")

        elif "tell me about" in command:
            topic = command.replace("tell me about", "").strip()
            own_topic(topic)
        
        elif "turn off" in command :
            speak("Shutting down the assistant. Goodbye!")
            exit()    

        else:
            speak("Sorry, I didn't understand that command.")

def own_topic(topic):
    try:
        summary = wiki.summary(topic, sentences=3)
        speak(f"Here's what I found about {topic}: {summary}")
    except wiki.exceptions.DisambiguationError as e:
        speak(f"The topic '{topic}' is ambiguous. Here are some options: {e.options}")
    except wiki.exceptions.HTTPTimeoutError:
        speak("I'm having trouble connecting to Wikipedia. Please check your internet connection.")
    except wiki.exceptions.RedirectError:
        speak("The topic may have been moved. Please try a different topic.")
    except wiki.exceptions.PageError:
        speak(f"Sorry, I couldn't find any information about {topic}. Please try another topic.")
    except Exception as e:
        speak(f"An error occurred: {str(e)}")

# Main Loop
def run_jarvis():
    global last_active_time
    sleep_message_shown = False
    assistant_active = False

    print("::::::::::JARVIS::::::::::")
    speak("Hello Boss, I'm JARVIS. How can I help you?")

    while True:
        current_time = time.time()

        if current_time - last_active_time > INACTIVITY_TIMEOUT and assistant_active:
            if not sleep_message_shown:
                speak("I am going into sleep mode due to inactivity.")
                print("Assistant is in sleep mode due to inactivity.")
                sleep_message_shown = True
                assistant_active = False
            continue

        if not assistant_active:
            print("Assistant is in sleep mode. Please say 'Jarvis' to wake up.")
            command = listen()
            if command and "jarvis" in command:
                assistant_active = True
                speak("I am awake now. How can I assist you?")
                last_active_time = time.time()  # Reset last active time
                continue

        if assistant_active:
            command = listen()
            if command:
                handle_command(command)
                sleep_message_shown = False

if __name__ == "__main__":
    run_jarvis()