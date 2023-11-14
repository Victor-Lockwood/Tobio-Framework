from naoqi import ALProxy

tts = ALProxy("ALTextToSpeech", "192.168.1.3", 9559)
tts.say("Hello, world!")