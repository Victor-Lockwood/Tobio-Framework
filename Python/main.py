import sys

import OpenAIModels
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
f = open("transcription.txt")
lines = f.readlines()

# Setup for some talking
chat = OpenAIModels.Chat(max_tokens=100)
chat.messages = []
chat.messages.append({"role": "system", "content": "You are a robot named Tobio. Keep your answers brief unless you "
                                                   "REALLY want to say more."})

chat.messages.append({"role": "user", "content": "Tell me something cool."})
chat.talk(GPT_BASE_URL=GPT_BASE_URL, GPT_TOKEN=GPT_TOKEN, ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT, debug=False)

keep_talking = True
while keep_talking:
    new_message = sys.stdin.readline()
    if new_message.upper().strip('\n') == 'STOP':
        keep_talking = False
    else:
        chat.messages.append({"role": "user", "content": new_message})
        chat.talk(GPT_BASE_URL=GPT_BASE_URL, GPT_TOKEN=GPT_TOKEN, ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT, debug=False)
