import ast
import json

from naoqi import ALProxy
import requests
import os
import OpenAIModels

# Robot vars
ROBOT_IP = "Tobio.local"
ROBOT_PORT = 9559

# GPT vars
GPT_BASE_URL = "https://api.openai.com/v1"
GPT_TOKEN = os.getenv("TOBIO")

chat = OpenAIModels.Chat(max_tokens=100)
chat.messages = [{"role": "system", "content": "You are a robot named Tobio. Keep your answers brief unless you REALLY want to say more."},
                 {"role": "user", "content": "Tell me something cool."}]

data = json.dumps(chat, cls=OpenAIModels.ModelJsonEncoder)
r = requests.post(GPT_BASE_URL + "/chat/completions",
                  data=data,
                  headers={'Authorization': 'Bearer ' + GPT_TOKEN,
                           'Content-Type': 'application/json'})

response = json.loads(r.content)
final_response = response["choices"][0]["message"]["content"].encode('ascii', 'ignore')

print final_response

# Set the proxies for working with the robot
# ALTextToSpeech for speaking, ALMotion for moving
tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
# motion = ALProxy("ALMotion", ROBOT_IP, ROBOT_PORT)

# Get ready to move
# motion.setStiffnesses("Body", 1.0)
# motion.moveInit()
#s
# # motion.moveTo(0.5, 0, 0)
tts.say(final_response)
