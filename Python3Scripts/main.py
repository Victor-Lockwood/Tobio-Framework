import whisper
import sys
import os

if __name__ == '__main__':
    print(sys.version)
    model = whisper.load_model("base", device="cuda")
    path = os.path.join(os.getcwd(), "GLaDOS.mp3")
    result = model.transcribe(path)
    f = open("transcription.txt", "w")
    transcription = result["text"]
    f.write(transcription)
    print(transcription)

