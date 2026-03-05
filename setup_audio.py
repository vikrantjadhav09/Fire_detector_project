from gtts import gTTS
import os

def generate_alert():
    text = "Fire detected! Please evacuate immediately."
    
    print(f"Generating audio for: '{text}'")
    tts = gTTS(text=text, lang='en')
    tts.save("alert.mp3")
    print("alert.mp3 has been created successfully!")

if __name__ == "__main__":
    generate_alert()
