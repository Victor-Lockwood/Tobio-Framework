import json

import requests
import OpenAIModels
from naoqi import ALProxy

# Make Tobio say something from GPT.
# TODO: Add parameters for input text
# TODO: Cache responses for context window.
def talk(GPT_BASE_URL, GPT_TOKEN, ROBOT_IP, ROBOT_PORT):
    chat = OpenAIModels.Chat(max_tokens=100)
    chat.messages = [{"role": "system",
                      "content": "You are a robot named Tobio. Keep your answers brief unless you REALLY want to say more."},
                     {"role": "user", "content": "Tell me something cool."}]

    data = json.dumps(chat, cls=OpenAIModels.ModelJsonEncoder)
    r = requests.post(GPT_BASE_URL + "/chat/completions",
                      data=data,
                      headers={'Authorization': 'Bearer ' + GPT_TOKEN,
                               'Content-Type': 'application/json'})

    response = json.loads(r.content)
    final_response = response["choices"][0]["message"]["content"].encode('ascii', 'ignore')

    # Set the proxies for working with the robot
    # ALTextToSpeech for speaking, ALMotion for moving
    tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
    # motion = ALProxy("ALMotion", ROBOT_IP, ROBOT_PORT)

    # Get ready to move
    # motion.setStiffnesses("Body", 1.0)
    # motion.moveInit()
    # s
    # # motion.moveTo(0.5, 0, 0)
    tts.say(final_response)