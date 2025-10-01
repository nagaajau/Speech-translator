import speech_recognition
import gtts
import playsound
from deep_translator import GoogleTranslator
import subprocess
def speak(text, speaking_rate=180):
    subprocess.run(['say', '-r', str(speaking_rate), text])

recognizer = speech_recognition.Recognizer()
count=0
with speech_recognition.Microphone() as source:
    print("Say something!")
    voice = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(voice, language="en")
        print(text)
        count+=1
    except:
        print("Speak in only english")


if(count==1):
    translator = GoogleTranslator(source='auto', target='te')
    translation = translator.translate(text)
    print(translation)
    speak(translation)


converted_audio = gtts.gTTS(translation, lang="en")
converted_audio.save("Voice.mp3")
playsound.playsound("Voice.mp3")
