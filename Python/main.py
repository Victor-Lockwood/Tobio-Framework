from naoqi import ALProxy
import requests

robot_ip = "Tobio.local"
port = 9559

r = requests.get("https://google.com")
tts = ALProxy("ALTextToSpeech", robot_ip, port)
motion = ALProxy("ALMotion", robot_ip, port)
motion.setStiffnesses("Body", 1.0)
motion.moveInit()
#motion.moveTo(0.5, 0, 0)
tts.say("Hello, world!")