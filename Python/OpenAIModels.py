import json
import os
import subprocess
from json import JSONEncoder

import requests
from naoqi import ALProxy

import robot_functions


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

        # TODO: I swear this worked with plain API calls...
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
        # self.tool_choice = "auto" #{"type": "function", "function": {"name": "speak"}}
        self.temperature = temperature
        self.top_p = top_p
        self.n = n
        self.stream = stream
        self.max_tokens = max_tokens
        self.presence_penalty = presence_penalty
        self.frequency_penalty = frequency_penalty

    # Make Tobio say something from GPT.
    def sendToGpt(self, ROBOT_IP, ROBOT_PORT, retain_context):
        data = self.messages

        # Dump messages into file for processing on the GPT script side
        f = open('conversation.json', 'r+')
        f.seek(0)
        f.truncate()
        json.dump(data, f, indent=1)
        f.close()

        script_path = os.path.join(os.getcwd(), '../Python3Scripts/gpt_handler.py')
        final_response = subprocess.check_output(['python3', script_path], shell=True)
        print(final_response)

        try:
            requested_action = json.loads(final_response)
        except:
            self.messages.append({"role": "user", "content": "That was not valid JSON in the format requested, please regenerate.  Do not apologize."})
            self.sendToGpt(ROBOT_IP, ROBOT_PORT, True)
            return

        # Get the full results and load them into the current chat context
        f = open('conversation.json', 'r+')
        self.messages = json.load(f)
        f.close()

        function = requested_action["function"].encode('ascii', 'ignore').lower()

        # Execute the requested action
        if function == "speak":
            # Set the proxies for working with the robot
            # ALTextToSpeech for speaking, ALMotion for moving
            tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
            tts.say(requested_action["text"].encode('ascii', 'ignore'))
        elif function == "change_posture":
            posture_proxy = ALProxy("ALRobotPosture", ROBOT_IP, ROBOT_PORT)
            posture = requested_action["posture"].encode('ascii', 'ignore')

            if posture.lower() == "crouch":
                motion_proxy = ALProxy("ALMotion", ROBOT_IP, ROBOT_PORT)
                robot_functions.change_posture(posture_proxy, posture, motion_proxy)
            else:
                robot_functions.change_posture(posture_proxy, posture, None)
        elif function == "move":
            motion_proxy = ALProxy("ALMotion", ROBOT_IP, ROBOT_PORT)
            robot_functions.move_simple(motion_proxy, requested_action["movement_position"].encode('ascii', 'ignore'))


        # # Add the new message into the list if we aren't in debug
        # # This is to save on tokens for testing.
        # if not retain_context:
        #     new_message = {"role": "assistant", "content": final_response}
        #     self.messages.append(new_message)


# Need this to pass into json.dumps() to get JSON version of our objects
class ModelJsonEncoder(JSONEncoder):
    def default(self, o):
        return o.__dict__
