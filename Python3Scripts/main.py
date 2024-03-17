import whisper
import sys
import os
import paramiko

ROBOT_IP = "Tobio.local"
ROBOT_PORT = 9559
ROBOT_PASS = os.getenv("TOBIO_PASS")
ROBOT_FILE_PATH = "/home/nao/test.wav"

# Referred to here for getting the sound file:
# https://stackoverflow.com/questions/76490223/accessing-data-from-the-nao-robot-in-python

# TODO: Rename the sound file on both ends.
if __name__ == '__main__':
    # Get the file
    local_path = os.getcwd() + "\\test.wav"

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(ROBOT_IP, username="nao", password=ROBOT_PASS)
    sftp = ssh.open_sftp()
    sftp.get(ROBOT_FILE_PATH, local_path)

    model = whisper.load_model("base", device="cuda")
    path = os.path.join(os.getcwd(), local_path)
    result = model.transcribe(path)
    f = open("transcription.txt", "w")
    transcription = result["text"]
    f.write(transcription)
    print(transcription)
    f.close()
    ssh.close()

