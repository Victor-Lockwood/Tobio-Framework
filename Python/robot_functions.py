import base64
import os
import subprocess

from naoqi import ALProxy


def take_picture(ROBOT_IP, ROBOT_PORT, chat, message):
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

    # TODO: Add option to only save n number of images
    image_message = {
        "role": "user",
        "content": [
            {"type": "text", "text": message},
            {
                "type": "image_url",
                "image_url": url
                # "image_url": {
                #     "url": url
                # }
            }
        ]
    }

    chat.messages.append(image_message)

    return encoded_image

def transcribe_audio():
    f = open("transcription.txt")
    lines = f.readlines()

    user_message = ""

    for line in lines:
        user_message += line

    return user_message
