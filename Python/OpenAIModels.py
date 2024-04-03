import json
import os
import subprocess
from json import JSONEncoder

import requests
from naoqi import ALProxy


# Body for a completion request.
class Completion:
    def __init__(self, prompt, temperature=0.7, max_tokens=250, model="gpt-4-1106-preview"):
        self.prompt = prompt
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.model = model


class Chat:

    # Constructor.  Most stuff is defaulted.
    def __init__(self, model="gpt-4-vision-preview", temperature=0, top_p=1, n=1, stream=False, max_tokens=250,
                 presence_penalty=0, frequency_penalty=0):
        self.messages = None
    #     self.tools = [
    #     {
    #         "type": "function",
    #         "function": {
    #             "name": "talkAboutPicture",
    #             "description": "Tell me about a picture",
    #             "parameters": {
    #                 "type": "object",
    #                 "properties": {
    #                     "verbalOutput": {
    #                         "type": "string",
    #                         "description": "What you want to say",
    #                     }
    #                 },
    #                 "required": ["verbalOutput"],
    #             },
    #         },
    #     }
    # ]
        self.model = model
        #self.tool_choice = "auto" #{"type": "function", "function": {"name": "speak"}}
        self.temperature = temperature
        self.top_p = top_p
        self.n = n
        self.stream = stream
        self.max_tokens = max_tokens
        self.presence_penalty = presence_penalty
        self.frequency_penalty = frequency_penalty

    # Make Tobio say something from GPT.
    def sendToGpt(self, GPT_BASE_URL, GPT_TOKEN, ROBOT_IP, ROBOT_PORT, retain_context):
        data = self.messages #json.dumps(self, cls=ModelJsonEncoder)
        # r = requests.post(GPT_BASE_URL + "/chat/completions",
        #                   data=data,
        #                   headers={'Authorization': 'Bearer ' + GPT_TOKEN,
        #                            'Content-Type': 'application/json'})
        #
        # response = json.loads(r.content)
        #
        # # Yucky but what're you gonna do
        # # TODO: Handle case where he chooses a tool to use
        # final_response = response["choices"][0]["message"]["content"].encode('ascii', 'ignore')

        f = open('conversation.json', 'r+')
        f.seek(0)
        f.truncate()
        json.dump(data, f, indent=1)
        f.close()

        script_path = os.path.join(os.getcwd(), '../Python3Scripts/gpt_handler.py')
        final_response = subprocess.check_output(['python3', script_path], shell=True)
        print(final_response)

        # # Set the proxies for working with the robot
        # # ALTextToSpeech for speaking, ALMotion for moving
        # tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
        # tts.say(final_response)

        # Add the new message into the list if we aren't in debug
        # This is to save on tokens for testing.
        if not retain_context:
            new_message = {"role": "assistant", "content": final_response}
            self.messages.append(new_message)


# Need this to pass into json.dumps() to get JSON version of our objects
class ModelJsonEncoder(JSONEncoder):
    def default(self, o):
        return o.__dict__
