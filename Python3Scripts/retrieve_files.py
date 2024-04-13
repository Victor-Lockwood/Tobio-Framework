import shutil

from datetime import datetime
import os
import paramiko

ROBOT_IP = "Tobio.local"
ROBOT_PASS = os.getenv("TOBIO_PASS")

ROBOT_FILE_PATH = "/home/nao/capture.jpg"
ROBOT_SOUND_FILE_PATH = "/home/nao/recording.wav"

"""
This script retrieves the sound file and the image captured by the robot via SFTP.
Change the paths above for your specific use case.
"""
if __name__ == '__main__':
    # Setup file names and paths for image.  Prepare file name for local archival.
    local_name_with_date = "capture_" + datetime.now().strftime("%m-%d-%Y-%H%M%S") + ".jpg"
    local_name = "capture.jpg"
    local_path = os.getcwd() + "\\" + local_name
    local_path_with_date = os.getcwd() + "\\archived_images\\" + local_name_with_date

    # Setu file names and paths for the recording.
    local_name_audio = "recording.wav"
    local_audio_path = os.getcwd() + "\\" + local_name_audio

    # Grab the picture and recording with SFTP
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(ROBOT_IP, username="nao", password=ROBOT_PASS)

    sftp = ssh.open_sftp()
    sftp.get(ROBOT_FILE_PATH, local_path)
    sftp.get(ROBOT_SOUND_FILE_PATH, local_audio_path)

    ssh.close()

    # Copy the image and rename the copy.  This is for record keeping.
    # capture.jpg is the working copy
    shutil.copy(local_path, local_path_with_date)
