import base64
import os
import subprocess

from naoqi import ALProxy


def take_picture(ROBOT_IP, ROBOT_PORT, chat):
    camera = ALProxy("ALPhotoCapture", ROBOT_IP, ROBOT_PORT)
    tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
    camera.setResolution(2)
    camera.setPictureFormat("jpg")
    camera.takePicture("/home/nao/", "capture", True)

    script_path = os.path.join(os.getcwd(), '../Python3Scripts/photo_retrieval.py')
    exit_code = subprocess.call(['python3', script_path], shell=True)

    with open("capture.jpg", "rb") as image:
        encoded_image = base64.b64encode(image.read())

    print("Image taken.")

    url = "data:image/jpeg;base64," + encoded_image

    image_message = {
        "role": "user",
        "content": [
            # {"type": "text", "text": "This is the robot's (your body's) current view.  What would you like to do in here?"},
            {
                "type": "image_url",
                "image_url": {
                    "url": url
                }
            }
        ]
    }

    chat.messages.append(image_message)

    return encoded_image

def transcribe_audio(chat):
    f = open("transcription.txt")
    lines = f.readlines()

    user_message = ""

    for line in lines:
        user_message += line

    chat.messages.append({"role": "user", "content": user_message})
