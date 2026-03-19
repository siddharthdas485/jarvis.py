import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI
import tkinter as tk
client = OpenAI(api_key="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")


recogniser = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "40a26cd36a9e415d883dc42ddc708c02"


def start_listening():
    status_label.config(text="Listening...")

app = tk.Tk()
app.title("Jarvis AI")
app.geometry("400x300")

title = tk.Label(app, text="JARVIS", font=("Arial", 20))
title.pack()

status_label = tk.Label(app, text="Click Start", font=("Arial", 12))
status_label.pack(pady=20)

start_btn = tk.Button(app, text="Start", command=start_listening)
start_btn.pack()

app.mainloop()

def speak(text):
    engine.say(text)
    engine.runAndWait() 
    
def aiProcess(command):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant named jarvis"},
                {"role": "user", "content": command}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("AI Error:", e)
        return "Sorry, I am unable to process that."
    
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")   
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com") 
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com") 
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")     
    elif "open chat gpt" in c.lower():
        webbrowser.open("https://chatgpt.com") 
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif "open netmirror" in c.lower():
        webbrowser.open("https://netmirror.com")         
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link) 
        
    elif "news" in c.lower():
        speak("Fetching the latest news")

        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        r = requests.get(url)

        if r.status_code == 200:
            print("News response:", r.status.code)
            data = r.json()

            articles = data["articles"]

            for article in articles[:5]:
                speak(article["title"])

        else:
            speak("Sorry, I could not fetch the news")
            
    else:
        #let openai handel the request
        output = aiProcess(c)
        speak(output)        
    
if __name__ == "__main__":
    speak("initializing jarvis....")
    while True:
        # listen for the wake word "jarvis"
        #obtain audio from the microphone
        r = sr.Recognizer()
            
         
        # recoginse speech using google
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source)
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            try:
                word = r.recognize_google(audio)
                print("heard:", word)
            except Exception as e:
                print("Speech error:", e)
                continue    
            if "jarvis" in word.lower():
                speak("yes boss, I am listening")
                # listen for command
                with sr.Microphone() as source:
                    print("Jarvis Acive...")
                    try:
                        audio = r.listen(source, timeout=5, phrase_time_limit=5)
                        command = r.recognize_google(audio)
                        print("Command:", command)
                    except Exception as e:
                        print("Command error:", e)
                        continue    
                    
                    
                    processCommand(command)
                    
        except Exception as e:
            print("Error: {0}".format(e))                                   