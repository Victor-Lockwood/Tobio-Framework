from faster_whisper import WhisperModel
import os

ROBOT_IP = "Tobio.local"
ROBOT_PASS = os.getenv("TOBIO_PASS")
ROBOT_FILE_PATH = "/home/nao/recording.wav"

# Referred to here for getting the sound file:
# https://stackoverflow.com/questions/76490223/accessing-data-from-the-nao-robot-in-python

# TODO: Rename the sound file on both ends.
if __name__ == '__main__':
    # Get the file
    local_path = os.getcwd() + "\\recording.wav"

    model = WhisperModel("medium.en", device="cuda", compute_type="float32")
    path = os.path.join(os.getcwd(), local_path)
    result, _ = model.transcribe(path)
    f = open("transcription.txt", "w")
    transcription_list = list(result)  # result["text"]

    transcription = ""
    for line in transcription_list:
        transcription += line.text

    f.write(transcription)
    print(transcription)
    f.close()
