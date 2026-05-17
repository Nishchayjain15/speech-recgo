import requests
import json
import pyttsx3
import speech_recognition as sr


text_speech = pyttsx3.init()
# voices = text_speech.getProperty('voices')
# text_speech.setProperty('voice', voices[1].id)
text_speech.setProperty('rate',125)

def greetings_fn():
    try:
        text_speech.say("Hi I'm gandu your personal weather assistant ,may I know your name ")
        text_speech.runAndWait()
    except Exception:
        print('erro in greetings')


def listener_fn():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print('in listener')
        audio = recognizer.listen(source,timeout=5)
    try:
         print('heard')
         text = recognizer.recognize_google(audio)
         print('recog')
         return text
    except sr.UnknownValueError:
        print("Sorry, could not understand audio.")
        return "Error"
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))
        return "Error"
    except Exception:
        print('error in listening')
        return "Error"


def speaker_fn(text):
    try:
        text_speech.say(text)
        text_speech.runAndWait()
    except Exception:
        print('error in speaking')


def fetch_weather_fn(city):
    try:
        url = f"https://api.weatherapi.com/v1/current.json?key=7e50fb9f3e06481f87140344232710={city}"
        r = requests.get(url)
        wdic = json.loads(r.text)
        w = wdic["current"]["temp_c"]
        cond = wdic['current']['condition']['text']
        wspeed = wdic['current']['wind_mph']
        humid = wdic['current']['humidity']
        text=f"Welcome to todays weather forecasting {city} temperature is {w} humidity will be {humid} wind will blow at {wspeed} miles per hour you will experience {cond} Thats all for todays forecast have a nice day Namaskaar"
        speaker_fn(text)
    except Exception:
        print('error in fetching weather')




if __name__=="__main__":

    greetings_fn()
    name = listener_fn()
    if name == 'Error':
        speaker_fn('Sorry Could not serve at the moment try again later')
        exit(0)

    while True:
        print('in loop')
        speaker_fn(f'Hi {name} please let me know the city you would like to know the weather for')
        print('after')
        city = listener_fn()
        if city == 'Error':
            speaker_fn('Sorry Could not serve at the moment try again later')
            exit(0)
        speaker_fn(f'Fetching weather for {city}')
        fetch_weather_fn(city)
        speaker_fn(f'{name} would you like to know about any other city')
        cond=listener_fn()
        print(cond)
        if cond=='NO' or cond=='No' or cond=='no':
            speaker_fn('Tata Bye Bye')
            break;



