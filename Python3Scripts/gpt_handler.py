import os
import sys
import json
from openai import OpenAI

def main():
    GPT_TOKEN = os.getenv("TOBIO")
    GPT_MODEL = "gpt-4-1106-vision-preview"

    json_file = 'conversation.json'
    n_images = 2
    client = OpenAI(api_key=GPT_TOKEN)

    # First arg is the script name
    if len(sys.argv) > 1:
        json_file = sys.argv[1]
    if len(sys.argv) > 2:
        n_images = int(sys.argv[2])

    # Get current conversation messages, tack on the new one
    f = open(json_file, 'r+')
    data = json.load(f)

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

    #tools = get_tools()

    # Send it off, get a response
    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=data_to_send,
        #tools=tools,
        #tool_choice="auto"
    )

    agent_message = response.choices[0].message.content

    data_to_send.append({"role": "assistant", "content": agent_message})

    #TODO: Use this to return selected tool when we get to functions instead
    sys.stdout.write(agent_message)

    f.seek(0)
    f.truncate()
    json.dump(data_to_send, f, indent=1)
    f.close()

    sys.exit(0)


def get_tools():
    tools = [
        {
            "type": "function",
            "function": {
                "name": "stand",
                "description": "Stand your robot body up.",
                # "parameters": {
                #     "type": "object",
                #     "properties": {
                #         "location": {
                #             "type": "string",
                #             "description": "The city and state, e.g. San Francisco, CA",
                #         },
                #         "format": {
                #             "type": "string",
                #             "enum": ["celsius", "fahrenheit"],
                #             "description": "The temperature unit to use. Infer this from the users location.",
                #         },
                #     },
                #     "required": ["location", "format"],
                # },
            }
        }
    ]

    return tools


if __name__ == '__main__':
    main()
