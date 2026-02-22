from listener import VoiceListener
from translator import CodeTranslator
from executor import CodeExecutor
from file_writer import VisualWriter

def main():
    listener = VoiceListener()
    translator = CodeTranslator()
    executor = CodeExecutor()
    writer = VisualWriter()

    listener.speak("Welcome to VoiceCoder Visual Edition.")
    listener.speak("I will write your code into a file and open it in IDLE.")
    listener.speak("You can say things like 'print hello world' or 'set x to 5'.")
    listener.speak("Say 'exit' or 'stop' to quit.")

    while True:
        text = listener.listen()
        
        if not text:
            # If nothing was heard, listener.listen() already printed feedback
            continue
            
        if any(keyword in text for keyword in ["exit", "stop", "quit"]):
            listener.speak("Goodbye!")
            break
            
        code = translator.translate(text)
        
        if code:
            listener.speak(f"Generated: {code}")
            writer.add_code(code)
            
            listener.speak("Should I execute it as well?")
            confirmation = listener.listen()
            if confirmation and ("yes" in confirmation or "run" in confirmation or "ok" in confirmation):
                result = executor.execute(code)
                listener.speak("Result:")
                print(result)
                listener.speak(result)
        else:
            listener.speak("I couldn't translate that. Try saying it differently.")

if __name__ == "__main__":
    main()
