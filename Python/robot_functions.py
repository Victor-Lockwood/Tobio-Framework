import base64
import math
import os
import subprocess

from naoqi import ALProxy

acceptable_postures = ["StandInit", "SitRelax", "StandZero", "Stand", "Crouch", "Sit"]


def retrieve_recording_and_photo():
    script_path = os.path.join(os.getcwd(), '../Python3Scripts/retrieve_files.py')
    exit_code = subprocess.call(['python3', script_path], shell=True)


def take_picture(ROBOT_IP, ROBOT_PORT):
    print('Taking picture...')
    camera = ALProxy("ALPhotoCapture", ROBOT_IP, ROBOT_PORT)
    camera.setResolution(2)
    camera.setPictureFormat("jpg")
    camera.takePicture("/home/nao/", "capture", True)
    print("Image taken.")


def add_picture_to_chat(chat, message):
    with open("capture.jpg", "rb") as image:
        encoded_image = base64.b64encode(image.read())

    url = "data:image/jpeg;base64," + str(encoded_image)

    image_message = {
        "role": "user",
        "content": [
            {"type": "text", "text": message},
            {
                "type": "image_url",
                "image_url": url
            }
        ]
    }

    chat.messages.append(image_message)

    return encoded_image


def transcribe_audio():
    # Process audio
    print("Transcribing.")
    script_path = os.path.join(os.getcwd(), '../Python3Scripts/transcribe.py')
    exit_code = subprocess.call(['python3', script_path], shell=True)

    print("Transcription finished.")

    f = open("transcription.txt")
    lines = f.readlines()

    user_message = ""

    for line in lines:
        user_message += line

    return user_message


# TODO: Consider different stiffnesses
# Stiffness 1.0: Full torque
# Stiffness 0.0: Free joint
def change_posture(posture_proxy, posture, motion_proxy=None):
    if is_acceptable_posture(posture):
        posture_proxy.goToPosture(posture, 1.0)

        if motion_proxy and posture.lower() == "crouch":
            motion_proxy.rest()
        return True
    else:
        return False


# TODO: See if y axis will make him turn or just side step
def move_simple(move_proxy, command):
    if command == "turn_right":
        move(move_proxy, 0, 0, math.radians(-90))
    elif command == "turn_left":
        move(move_proxy, 0, 0, math.radians(90))
    elif command == "forward":
        move(move_proxy, 0.1, 0, 0)
    elif command == "backward":
        move(move_proxy, -0.1, 0, 0)


# 90 degrees is about 1.75 radians (turn left)
# Clockwise, go negative (turn right)
def move(move_proxy, x, y, theta):
    move_proxy.wakeUp()
    move_proxy.moveInit()
    move_proxy.moveTo(x, y, theta)
    move_proxy.waitUntilMoveIsFinished()

    return True


def is_acceptable_posture(posture):
    if posture in acceptable_postures:
        return True
    else:
        return False
