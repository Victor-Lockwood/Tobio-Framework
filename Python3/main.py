import whisper

if __name__ == '__main__':
    model = whisper.load_model("base", device="cuda")
    result = model.transcribe("GLaDOS2.mp3")
    f = open("transcription.txt", "w")
    transcription = result["text"]
    f.write(transcription)
    print(transcription)

