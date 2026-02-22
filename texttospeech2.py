import pyttsx3
engine= pyttsx3.init()
name = input("Enter your name:")
engine.say("Hello My Friend!"+name)
engine. runAndWait()
