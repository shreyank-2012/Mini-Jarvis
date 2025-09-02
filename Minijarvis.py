import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from fuzzywuzzy import process

recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open telegram" in c:
        webbrowser.open("https://web.telegram.org/")
    elif "open youtube" in c:
        webbrowser.open("https://www.youtube.com/")
    elif "open linkedin" in c:
        webbrowser.open("https://www.linkedin.com/")
    elif "play" in c:
        try:
            song_name = c.split("play", 1)[1].strip()
            # Use fuzzy matching
            print("Trying to match:", song_name)
            match, score = process.extractOne(song_name, musicLibrary.music.keys())
            if score > 70:  # Set confidence threshold
                speak(f"Playing {match}")
                webbrowser.open(musicLibrary.music[match])
            else:
                speak(f"I couldn't find anything similar to {song_name}.")
        except IndexError:
            speak("Please tell me the name of the song you'd like me to play.")




if __name__ == "__main__":
    speak("Initialising Jarvis...")
    
    while True: #Listen for word jarvis and when said stop, it stops
        r =sr.Recognizer()
        


        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=2)
            word = r.recognize_google(audio)
            if (word.lower()=="jarvis"):
                speak("Yes sir") 
                #Listen for command
                with sr.Microphone() as source:
                 print("Jarvis Active...")
                 audio = r.listen(source)
                 command = r.recognize_google(audio)
                 print(f"You said: {command}")

                if "stop" in command:
                        speak("Jarvis Shutting down. Goodbye, Shreyank Sir!")
                        break

                processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e))