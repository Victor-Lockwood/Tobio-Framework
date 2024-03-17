import sys
import time

from naoqi import ALProxy, ALModule, ALBroker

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

isRecording = False
isDetecting = False

memory = None
SpeechDetector = None
chat = OpenAIModels.Chat(max_tokens=100)


# TODO: Choregraphe scripts indicate that proxies can be stuffed in local functions instead of needing to be available globally - consider breaking this out
class SpeechDetectorModule(ALModule):
    """
    Module for SpeechDetection.  Takes up space so just collapse it if necessary.
    """

    def __init__(self, name):
        ALModule.__init__(self, name)

        # Set up recorder
        self.recorder = ALProxy("ALAudioDevice")
        self.tts = ALProxy("ALTextToSpeech")

        # Like and subscribe
        global memory
        memory = ALProxy("ALMemory")
        memory.subscribeToEvent("SoundDetected", "SpeechDetector", "onSpeechDetected")
        print("Speech detector initialized.")

    def onSpeechDetected(self, *_args):
        """
        Detect some speech and record it.
        """

        global isRecording
        global isDetecting

        # self.tts.say("Speech detected.")
        print("Speech detected. isRecording: " + str(isRecording))

        isDetecting = True

        if isRecording:
            return
        isRecording = True

        path = "/home/nao/test.wav"

        # self.tts.say("Starting recording")
        print("Starting recording")
        self.recorder.startMicrophonesRecording(path)

        # Give the event another chance to run
        while isDetecting:
            isDetecting = False
            time.sleep(2)

        self.recorder.stopMicrophonesRecording()
        isRecording = False

        global memory
        memory.unsubscribeToEvent("SoundDetected", "SpeechDetector")
        # TODO: Process audio here, have Python 3 script do the heavy lifting with retrieving the file/transcribing
        script_path = os.path.join(os.getcwd(), '../Python3Scripts/main.py')
        exit_code = subprocess.call(['python3', script_path], shell=True)

        global chat
        chat.messages = []
        chat.messages.append(
            {"role": "system", "content": "You are a robot named Tobio. Keep your answers brief unless you "
                                          "REALLY want to say more."})

        f = open("transcription.txt")
        lines = f.readlines()

        user_message = ""

        for line in lines:
            user_message += line

        chat.messages.append({"role": "user", "content": user_message})
        chat.talk(GPT_BASE_URL=GPT_BASE_URL, GPT_TOKEN=GPT_TOKEN, ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT,
                  retain_context=False)

        print("All done recording, saved to " + path)
        memory.subscribeToEvent("SoundDetected", "SpeechDetector", "onSpeechDetected")

def test_main():
    foo = "bar"

def main():
    """Test in here so you don't break anything.
    Should I do branching instead?  Maybe, but I hate dealing with branches so bear with me."""
    broker = ALBroker("broker", "0.0.0.0", 0, ROBOT_IP, ROBOT_PORT)
    global SpeechDetector
    SpeechDetector = SpeechDetectorModule("SpeechDetector")

    # Snagged from the docs
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Interrupted by user, shutting down")
        broker.shutdown()
        sys.exit(0)


if __name__ == "__main__":
    test_main()
    # main()
