import speech_recognition as sr
import pyttsx3

class VoiceListener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        
        # Adjusting voice properties
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[0].id) # Usually a male voice
        self.engine.setProperty('rate', 150) # Speed of speech

    def speak(self, text):
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        with self.microphone as source:
            print("\n[READY] Speak now...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5) 
            try:
                # Reduced timeout for quicker feedback loop
                audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=8)
            except sr.WaitTimeoutError:
                print("[IDLE] Waiting for speech...")
                return None

        try:
            print("Recognizing...")
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            self.speak("Sorry, I did not understand that.")
            return None
        except sr.RequestError as e:
            self.speak("I'm having trouble connecting to the recognition service. Please check your internet connection.")
            print(f"Request Error: {e}")
            return None
        except Exception as e:
            self.speak("An unexpected error occurred.")
            print(f"Error: {e}")
            return None

if __name__ == "__main__":
    listener = VoiceListener()
    listener.speak("Testing microphone. Please say something.")
    text = listener.listen()
    if text:
        listener.speak(f"You said: {text}")
