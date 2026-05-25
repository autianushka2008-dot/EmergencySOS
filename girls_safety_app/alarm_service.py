import os
import sys
import subprocess


def play_alarm():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, "alarm.mp3")
    if sys.platform.startswith("win"):
        os.startfile(path)
    elif sys.platform == "darwin":
        subprocess.run(["open", path], check=False)
    else:
        subprocess.run(["xdg-open", path], check=False)
