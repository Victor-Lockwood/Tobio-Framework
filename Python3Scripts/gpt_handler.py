import base64
import os
import sys
import json
from openai import OpenAI

if __name__ == '__main__':
    GPT_TOKEN = os.getenv("TOBIO")
    GPT_MODEL = "gpt-4-1106-vision-preview"

    json_file = 'conversation.json'
    message = 'Not interested in the image, just showing you that as your current view.  Know anything cool?'

    send_image = True
    n_images = 2
    client = OpenAI(api_key=GPT_TOKEN)

    # First arg is the script name
    if len(sys.argv) > 1:
        json_file = sys.argv[1]
    if len(sys.argv) > 2:
        message = sys.argv[2]
    if len(sys.argv) > 3:
        if sys.argv[3] != 'True' and sys.argv[3] != 'true':
            send_image = False
    if len(sys.argv) > 4:
        n_images = int(sys.argv[4])

    # Get current conversation messages, tack on the new one
    f = open(json_file, 'r+')
    data = json.load(f)

    # message_to_send = {"role": "user", "content": message}
    #
    # if send_image:
    #     # Get the base64 encoded image
    #     with open("capture.jpg", "rb") as image:
    #         encoded_image = base64.b64encode(image.read()).decode("ascii")
    #
    #     image_url = "data:image/jpeg;base64," + encoded_image
    #
    #     message_to_send = {
    #         "role": "user",
    #         "content": [
    #             {"type": "text", "text": message},
    #             {
    #                 "type": "image_url",
    #                 "image_url": image_url
    #             }
    #         ]
    #     }
    #
    # data.append(message_to_send)
    data_to_send = data.copy()

    # Clean out images from our data to send if specified
    if n_images > -1:
        counter = 0

        for i, entry in reversed(list(enumerate(data))):
            if not isinstance(entry["content"], str) and entry["content"][1]['type'] == 'image_url':
                if counter < n_images:
                    counter += 1
                else:
                    embedded_text = entry["content"][0]["text"]
                    data_to_send[i] = {"role": "user", "content": embedded_text}

    # Send it off, get a response
    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=data_to_send
    )

    agent_message = response.choices[0].message.content

    data.append({"role": "assistant", "content": agent_message})

    #TODO: Use this to return selected tool when we get to functions instead
    sys.stdout.write(agent_message)

    f.seek(0)
    f.truncate()
    json.dump(data, f, indent=1)
    f.close()

    sys.exit(0)
