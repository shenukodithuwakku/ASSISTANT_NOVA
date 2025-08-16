from enum import Flag
import pyttsx3
import speech_recognition as sr
import eel
import time

from www.Youtube import takeCommand

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 174)
    eel.DisplayMessage(text)
    engine.say(text)
    engine.runAndWait()

@eel.expose
def takeCommands():

    r = sr.Recognizer()

    with sr.Microphone() as source:
        print('Listening.....')
        eel.DisplayMessage("Listening.....")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=1)

        audio = r.listen(source, 10, 6)

    try:
        print('Recognizing.....')
        eel.DisplayMessage("Recognizing.....")
        query = r.recognize_google(audio, language='en-uk')
        print(f"user said: {query}")
        eel.DisplayMessage(query)
        speak(query)
        time.sleep(2)
       
    except Exception as e:
        return ""
    
    return query.lower()

@eel.expose
def allCommands():

    try:
        query = takeCommands()
        print(query)

        if "open" in query:
            from engine.features import openCommand
            openCommand(query)

        elif "on youtube" in query:
            from engine.features import playYoutube
            playYoutube(query)


        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp, makeCall, sendMessage
            contact_no, name = findContact(query)
            if(contact_no != 0):
                speak("Which mode you want to use whatsapp or mobile")
                preferance = takeCommands()
                print(preferance)

                if "mobile" in preferance:
                    if "send message" in query or "send sms" in query: 
                        speak("what message to send")
                        message = takeCommands()
                        sendMessage(message, contact_no, name)
                    elif "phone call" in query:
                        makeCall(name, contact_no)
                    else:
                        speak("please try again")
                elif "whatsapp" in preferance:
                    message = ""
                    if "send message" in query:
                        message = 'message'
                        speak("what message to send")
                        query = takeCommands()
                                        
                    elif "phone call" in query:
                        flag = 'call'
                    else:
                        flag = 'video call'

                    whatsApp(contact_no, query, flag, name)

        else:
            print("not run")
    except:
        print("Error")

    eel.ShowHood()

