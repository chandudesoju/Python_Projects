import speech_recognition as sr
import edge_tts
import pygame
import webbrowser
import time
from google import genai 
from google.genai import types
from google.genai import errors
import os

recognizer = sr.Recognizer()
recognizer.energy_threshold = 100
recognizer.pause_threshold = 1

songs = {
    'fear' : 'https://youtu.be/CKpbdCciELk',
    'dhruva' : 'https://youtu.be/RcMQuy1ObeY',
    'jersey' : 'https://youtu.be/_xuI60USDjw',
    'jalsa' : 'https://youtu.be/JAZKCwwn6Bk'
}
voice="en-IN-PrabhatNeural"
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

pygame.mixer.init()
def generate_speech(text):
    communicate = edge_tts.Communicate(text, voice, rate="+7%", pitch="-15Hz")
    communicate.save_sync('audio.mp3')
    
    pygame.mixer.music.load('audio.mp3')
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        pygame.time.wait(50)
    pygame.mixer.music.unload()

def generate_ai_response(command):
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = command,
        config = types.GenerateContentConfig( max_output_tokens=200, candidate_count=1, temperature=1, system_instruction="You are Jarvis, a friendly and intelligent AI voice assistant. Speak in simple English with a natural, conversational tone. Keep responses short, ideally 7-8 sentences. Answer questions accurately and politely.do not ask questions or give suggestions after response", response_mime_type="text/plain")
    )
    return response.text

def execute(command):
    if 'open youtube' in command.lower():
        webbrowser.open("https://www.youtube.com/")
    elif 'open google' in command.lower():
        webbrowser.open("https://www.google.com/")
    elif 'open linkedin' in command.lower():
        webbrowser.open("https://www.linkedin.com/")
    elif 'open github' in command.lower():
        webbrowser.open("https://www.github.com/")
    elif 'current time' in command.lower():
        generate_speech(f'current system time is : {time.strftime("%I:%M %p")} and the date is : {time.strftime("%d-%m-%Y")}')
    elif 'play' in command.lower():
        if command.lower().split(' ')[1] in list(songs.keys()):
            song = command.lower().split(' ')[1]
            url = songs[song]
            webbrowser.open(url)
        else : 
            generate_speech(f"sorry, song not available, please refer from these : {list(songs.keys())}")
    else:
        result = generate_ai_response(command)
        print(result)
        generate_speech(result)

generate_speech("Initializing jarvis...")

Exit=True
while Exit :
    try : 
        with sr.Microphone() as source:
            print("listening...")
            audio_data = recognizer.listen(source,timeout=3,phrase_time_limit=2)

        print("recognizing...")
        text = recognizer.recognize_google(audio_data,language="en-IN")

        print(text.lower())

        if 'jarvis' in text.lower():
            generate_speech("yes boss...")

            while True:
                try: 
                    with sr.Microphone() as source:
                        print("jarvis active...")

                        action_audio = recognizer.listen(source,timeout=15)
                        command = recognizer.recognize_google(action_audio,language="en-IN")
                        print(command.lower())

                    if command.lower() == 'exit':
                        Exit = False
                        break
                    else :
                        execute(command)

                except sr.UnknownValueError: 
                    print("Sorry, I couldn't understand your voice...")

                except sr.RequestError as e:
                    print("Speech recognition service unavailable:", e)

                except sr.WaitTimeoutError as e:
                    print("WaitTimeoutError:", e)

                except errors.APIError as e:    
                    print("Gemini API Error:", e)

        elif text.lower() == 'exit':
            Exit = False

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand your voice...")

    except sr.RequestError as e:
        print("Speech recognition service unavailable:", e)

    except sr.WaitTimeoutError as e:
        print("WaitTimeoutError:", e)

    except errors.APIError as e:    
        print("Gemini API Error:", e)

pygame.mixer.quit()