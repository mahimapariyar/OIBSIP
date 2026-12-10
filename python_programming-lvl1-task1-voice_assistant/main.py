
import datetime
import speech_recognition as sr
import pyttsx3
import webbrowser
from urllib.parse import quote_plus


# Setting up voice assistant
recognizer = sr.Recognizer()
engine = pyttsx3.init()

engine.setProperty("rate", 170)


# Function to speak
def speak(text):

    print("ASSISTANT:", text)

    engine.say(text)
    engine.runAndWait()


# Function to listen to the user
def listen():

    try:
        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(source, duration=0.5)

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            command = recognizer.recognize_google(audio)

            print("YOU:", command)

            return command.lower()

    except sr.WaitTimeoutError:
        print("No voice detected.")
        return ""

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        return ""

    except sr.RequestError:
        speak("Please check your internet connection.")
        return ""

    except Exception as e:
        print("Something went wrong:", e)
        return ""


# Greeting based on current time
def greet():

    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning!")

    elif hour < 18:
        speak("Good afternoon!")

    else:
        speak("Good evening!")


# Tell current time
def tell_time():

    now = datetime.datetime.now()
    current_time = now.strftime("%I:%M %p")

    speak("The current time is " + current_time)


# Tell today's date
def tell_date():

    today = datetime.datetime.now()
    current_date = today.strftime("%A, %B %d, %Y")

    speak("Today's date is " + current_date)


# Search something on Google
def search_google(command):

    search_text = command.replace("search for", "", 1)
    search_text = search_text.replace("search", "", 1).strip()

    if search_text:

        speak("Searching Google for " + search_text)

        search_url = "https://www.google.com/search?q=" + quote_plus(search_text)

        webbrowser.open(search_url)

    else:
        speak("What would you like me to search for?")


# Check and perform user's command
def process_command(command):

    if not command:
        return True

    if "hello" in command or command == "hi":
        greet()

    elif "time" in command:
        tell_time()

    elif "date" in command or "today" in command:
        tell_date()

    elif "search" in command:
        search_google(command)

    elif any(word in command.split() for word in ["exit", "quit", "stop"]):
        speak("Goodbye! Have a nice day.")
        return False

    else:
        speak("Sorry, I don't know that command yet.")

    return True


# Main program
def main():

    speak("Hi! How can I help you?")

    speak(
        "You can say hello, ask me the time, "
        "ask for today's date, or search Google."
    )

    running = True

    while running:

        command = listen()

        running = process_command(command)


# Run the assistant
if __name__ == "__main__":
    main()
