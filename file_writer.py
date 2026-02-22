import os
import subprocess
import time

class VisualWriter:
    def __init__(self, filename="my_voice_code.py"):
        self.filename = os.path.abspath(filename)
        self.idle_process = None
        # Initialize file with a header
        with open(self.filename, "w") as f:
            f.write("# VoiceCoder Live Workspace\n# Commands you speak will appear here\n\n")

    def open_in_idle(self):
        if not self.idle_process:
            print(f"Opening {self.filename} in IDLE...")
            try:
                # On Windows, python -m idlelib starts IDLE
                self.idle_process = subprocess.Popen(["python", "-m", "idlelib", self.filename])
            except Exception as e:
                print(f"Failed to open IDLE: {e}")

    def add_code(self, code):
        if not code:
            return
        
        with open(self.filename, "a") as f:
            f.write(code + "\n")
        
        # We don't necessarily need to restart IDLE, but we should ensure it's open
        self.open_in_idle()

if __name__ == "__main__":
    writer = VisualWriter()
    writer.add_code("print('Hello World')")
    time.sleep(2)
    writer.add_code("x = 5")
