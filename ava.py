
import http.server
import socketserver
import threading
import webbrowser
import json
import pyttsx3
import speech_recognition as sr
import wikipedia
import os
import datetime
from bs4 import BeautifulSoup
import requests

#input type voice 
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
#0.id is for david voice
#to set voices property
engine.setProperty('voice',voices[1].id)

def speak(audio):
      engine.say(audio)
      engine.runAndWait() #function for speech audiability
def wishme():
        hour = int(datetime.datetime.now().hour) #stored the value in variable called hour
        if  hour>=0 and hour<12:
             speak("Good Morning!")

        elif hour<=12 and hour<18:
             speak("Good Afternoon!")

        else :
             speak("Good Evening!")
        day_of_week = datetime.datetime.now().strftime("%A")
        speak(f"Today is {day_of_week}Hello I am jarvis How can I assist you?")


def takeCommand():
    #it takes microphone input from the user and return atring output

     r = sr.Recognizer()
     with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1 #here it will take gap of one sec ,i.e will not consider it is complete
        audio = r.listen(source)

     try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"user said: {query}\n")
        speak(query)

     except Exception as e:
        # print(e)
        print("Sorry, can you repect yourself please")
        return "None"
     return query

def respond_to_basic_questions(query):
    if 'how are you' in query:
        speak("I'm doing great, thanks for asking! How can I assist you today?")
    elif 'who are you' in query:
        speak("I am Jarvis, your personal assistant. How can I help you?")
    elif 'what is your name' in query:
        speak("My name is Jarvis. How can I assist you?")
    else:
        speak("I'm sorry, I didn't understand that. Can you please repeat?")

# def tell_joke():
#     joke = pyjokes.get_joke(language='en', category='all')
#     speak(joke)

def get_weather(city):
    search_url = f"https://www.google.com/search?q=weather+in+{city}"
    response = requests.get(search_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    weather_info = soup.find('div', {'class': 'BNeawe iBp4i AP7Wnd'}).text
    speak(f"The weather in {city} is: {weather_info}")


class RequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('finaljarvis.html', 'rb') as file:
                self.wfile.write(file.read())
        elif self.path == '/script.js':
            self.send_response(200)
            self.send_header('Content-type', 'application/javascript')
            self.end_headers()
            with open('script.js', 'rb') as file:
                self.wfile.write(file.read())
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not found')

    def do_POST(self):
        if self.path == '/run-command':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            data = json.loads(body)
            command = data['command']
            # Process the command
            response = process_command(command)
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'response': response}).encode())
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not found')

def process_command(command):
    response=""
    # Process the command using the existing logic
    if 'what' in command:
        # ... (rest of the code remains the same)
    # ... (rest of the code remains the same)
     return response

def run_server():
    server_address = ('', 8000)
    httpd = http.server.HTTPServer(server_address, RequestHandler)
    print('Server running on port 8000...')
    httpd.serve_forever()



if __name__ == '__main__':
    threading.Thread(target=run_server).start()
    wishme()
    while True:
        query = takeCommand().lower()
        # Logic building for our AI
        if 'what' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.DisambiguationError as e:
                first_result = e.options[0]
                results = wikipedia.summary(first_result, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find any results for your query.")
            except Exception as e:
                speak("An error occurred while searching Wikipedia.")
                print(e)

        if 'who' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.DisambiguationError as e:
                first_result = e.options[0]
                results = wikipedia.summary(first_result, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find any results for your query.")
            except Exception as e:
                speak("An error occurred while searching Wikipedia.")
                print(e)

            if 'why' in query:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    first_result = e.options[0]
                    results = wikipedia.summary(first_result, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I couldn't find any results for your query.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    print(e)


            if 'how' in query:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    first_result = e.options[0]
                    results = wikipedia.summary(first_result, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I couldn't find any results for your query.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    print(e)


            if 'which' in query:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    first_result = e.options[0]
                    results = wikipedia.summary(first_result, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.PageError:
                     speak("Sorry, I couldn't find any results for your query.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    print(e)

            if 'where' in query:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    first_result = e.options[0]
                    results = wikipedia.summary(first_result, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I couldn't find any results for your query.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    print(e)

            if 'when' in query:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    first_result = e.options[0]
                    results = wikipedia.summary(first_result, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I couldn't find any results for your query.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    print(e)

        elif 'open youtube' in query:
             webbrowser.open("youtube.com")
             speak("opening youtube")

        elif 'open google' in query:
             webbrowser.open("google.com")
             speak("opening google")

        elif 'open stackoverflow' in query:
             webbrowser.open("stackoverflow.com")
             speak("opening stackoverflow")

        elif 'play music' in query:
              webbrowser.open("https://open.spotify.com/")
              speak("Opening Spotify web player")
    
        elif 'what is the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S:")
            speak(f"The time is {strTime}")

        elif 'open code' in query:
           codePath = 'C:\\Users\\Pranali\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe'
           os.startfile(codePath)
           speak("opening vscode")

        elif 'open notepad' in query:
            os.system('notepad.exe')

        # elif 'tell me a joke' in query:
        #     tell_joke()

        elif 'weather in' in query:
            city = query.split('in')[-1].strip()
            get_weather(city)




        







