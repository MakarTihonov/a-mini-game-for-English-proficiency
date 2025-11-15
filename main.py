import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 5
sample_rate = 44100


easy = {"кот" : "cat", "собака" : "dog", "пицца" : "pizza", "молоко" : "milk", "солнце" : "sun", "квартира" : "flat"}
medium = ["апельсин", "школа", "друг", "окно", "жёлтый", "одноклассник"]
hard = ["технология", "озеро", "информация", "произношение", "воображение", "воображение"]


word = input("Выбери уровень сложности: easy, medium, hard\n") 
if word == "easy":
    level = random.choice(easy)
if word == "medium":
    level = random.choice(medium)
if word == "hard":
    level = random.choice(hard)
print(level)

print("Говори...")
recording = sd.rec(
  int(duration * sample_rate), 
  samplerate=sample_rate,      
  channels=1,
  dtype="int16")               
sd.wait()

wav.write("output.wav", sample_rate, recording)
print("Запись завершена, теперь распознаём...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        print("Ты сказал:", text)
        translator = Translator()
        audio_true = translator.translate(text, dest='en')  # здесь 'en' — это английский
        if text == audio_true:
            print("Все верно!")
        else:
            print("Есть ошибки:(")
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
