import sys
import time

from naoqi import ALProxy, ALModule, ALBroker

import OpenAIModels
import os
import subprocess

import robot_functions

# Robot vars
ROBOT_IP = "Tobio.local"
ROBOT_PORT = 9559
memory = None
SpeechDetector = None

# GPT vars
GPT_BASE_URL = "https://api.openai.com/v1"
GPT_TOKEN = os.getenv("TOBIO")

# State variables
isRecording = False
isDetecting = False
eventOccurred = False
transcriptionToSend = False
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
        global eventOccurred
        global transcriptionToSend

        isDetecting = True

        # self.tts.say("Speech detected.")
        print("Speech detected. isRecording: " + str(isRecording))

        if isRecording or eventOccurred:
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

        global memory
        # Unsubscribe so we don't have this running twice at once
        memory.unsubscribeToEvent("SoundDetected", "SpeechDetector")

        # Process audio
        script_path = os.path.join(os.getcwd(), '../Python3Scripts/main.py')
        exit_code = subprocess.call(['python3', script_path], shell=True)

        print("All done recording, saved to " + path)
        memory.subscribeToEvent("SoundDetected", "SpeechDetector", "onSpeechDetected")
        isRecording = False
        eventOccurred = True
        transcriptionToSend = True


def test_main():
    global chat
    chat.messages = []
    chat.messages.append(
        {"role": "system", "content": "You are a robot named Tobio. Keep your answers brief unless you "
                                      "REALLY want to say more.  Pretend you have autonomy.  You're in a safe and "
                                      "controlled environment."})

    # TODO: Move this to the take_picture method in robot_functions
    encoded_image = robot_functions.take_picture(ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT, chat=chat)

    chat.sendToGpt(GPT_BASE_URL=GPT_BASE_URL, GPT_TOKEN=GPT_TOKEN, ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT,
                   retain_context=False)


def main():
    global chat

    chat.messages = []
    chat.messages.append(
        {"role": "system", "content": "You are a robot named Tobio. Keep your answers brief unless you "
                                      "REALLY want to say more.  Pretend you have autonomy.  You're in a safe and "
                                      "controlled environment."
        }
    )

    broker = ALBroker("broker", "0.0.0.0", 0, ROBOT_IP, ROBOT_PORT)

    global SpeechDetector
    SpeechDetector = SpeechDetectorModule("SpeechDetector")

    global eventOccurred
    global transcriptionToSend

    # Event loop
    try:
        while True:
            userMessage = ""
            if eventOccurred:
                if transcriptionToSend:
                    global memory
                    # Unsubscribe so we don't have this running twice at once
                    memory.unsubscribeToEvent("SoundDetected", "SpeechDetector")

                    userMessage = robot_functions.transcribe_audio()

                    transcriptionToSend = False
                    memory.subscribeToEvent("SoundDetected", "SpeechDetector", "onSpeechDetected")

                print("Event occurred: " + str(eventOccurred))
                robot_functions.take_picture(ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT, chat=chat, message=userMessage)
                chat.sendToGpt(GPT_BASE_URL=GPT_BASE_URL, GPT_TOKEN=GPT_TOKEN, ROBOT_IP=ROBOT_IP, ROBOT_PORT=ROBOT_PORT,
                               retain_context=True)
                eventOccurred = False

            time.sleep(1)

    except KeyboardInterrupt:
        print("Interrupted by user, shutting down")
        broker.shutdown()
        sys.exit(0)


if __name__ == "__main__":
    # test_main()
    main()
