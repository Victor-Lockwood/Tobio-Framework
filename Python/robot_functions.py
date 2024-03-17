import base64
import os
import subprocess

from naoqi import ALProxy


def take_picture(ROBOT_IP, ROBOT_PORT):
    camera = ALProxy("ALPhotoCapture", ROBOT_IP, ROBOT_PORT)
    tts = ALProxy("ALTextToSpeech", ROBOT_IP, ROBOT_PORT)
    camera.setResolution(2)
    camera.setPictureFormat("jpg")
    camera.takePicture("/home/nao/", "capture", True)

    script_path = os.path.join(os.getcwd(), '../Python3Scripts/photo_retrieval.py')
    exit_code = subprocess.call(['python3', script_path], shell=True)

    with open("capture.jpg", "rb") as image:
        encoded_image = base64.b64encode(image.read())

    return encoded_image
