import Speech
import os
import subprocess

# Robot vars
ROBOT_IP = "Tobio.local"
ROBOT_PORT = 9559

# GPT vars
GPT_BASE_URL = "https://api.openai.com/v1"
GPT_TOKEN = os.getenv("TOBIO")

# Speech.talk(GPT_BASE_URL, GPT_TOKEN, ROBOT_IP, ROBOT_PORT)

path = os.path.join(os.getcwd(), '../Python3Scripts/main.py')

# This calls a Python 3 script to run Whisper transcription.
# The sound file needs to be in the same directory as THIS script, not the transcription script
# It makes no sense.  I spent hours debugging it, but it works now so whatever.
exit_code = subprocess.call(['python3', path], shell=True)
