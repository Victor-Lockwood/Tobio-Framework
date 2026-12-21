# Tobio Framework
This code was created to incorporate the use of LLMs with old Nao robot models, specifically the V4.  It was originally built to work with GPT-4 Turbo Vision, but as of now the GPT-4 models appear to all be deprecated and discontinued.  I am unsure if the code as it currently stands can be easily modified to use modern models, as the API has most certainly changed.  The same goes for Whisper transcription.

This served as the basis of my capstone work during my undergrad at SUNY Oswego, and you can read more about the process of fixing the robots used for this project, the video of the presentation I gave and the accompanying poster from the links available on [my website](https://victor-lockwood.github.io).

## Requirements
- Python 2.7
- NaoQI Python SDK 2.1.4.13

## Implementation Details
The only Python SDK available for the Nao V4 is for Python 2.7, a very, very old version of Python that is not compatible with most modern libraries.  Because of this, I had to get creative.  The main driving program is written in Python 2.7, and anything that required a Python 3 library was called as a subprocess in a separate Python 3 script.  GPT conversations were saved as a JSON file by the driving script and then read by the Python 3 script to send off to GPT, which saved the conversation as a JSON file once again and was read back into the driving program for processing with the robot.

The verbal speech loop was handled by raising a SoundDetected event on the robot, which started an audio recording that stopped once sound activity was no longer detected and a specified amount of time passed.  Transcription was handled by a separate Python 3 script as well.

The robot could speak to the user as well as change posture and move around when asked.  Overall simple, but working with LLMs and robotics was still relatively new at the time.

This chat loop was not fast.  I'd estimate that it took about 30 seconds between the user speaking to the robot speaking its own response.  With modern models, systems and robots (that notably don't require a Python 2.7 driving script), response time is much more reasonable.  You can see a couple examples [here](https://github.com/Victor-Lockwood/Nao-Voice-Chat) and [here](https://github.com/Victor-Lockwood/When-Robots-Rate-Their-Own-Interactions).



