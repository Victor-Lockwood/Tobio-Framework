from json import JSONEncoder

# Body for a completion request.
class Completion:
    def __init__(self, prompt, temperature=0.7, max_tokens=250, model="gpt-4-1106-preview"):
        self.prompt = prompt
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.model = model


class Chat:
    def __init__(self, model="gpt-4-1106-preview", temperature=0, top_p=1, n=1, stream=False, max_tokens=250, presence_penalty=0, frequency_penalty=0):
        self.model = model
        self.temperature = temperature
        self.top_p = top_p
        self.n = n
        self.stream = stream
        self.max_tokens = max_tokens
        self.presence_penalty = presence_penalty
        self.frequency_penalty = frequency_penalty

# Need this to pass into json.dumps() to get JSON version of our objects
class ModelJsonEncoder(JSONEncoder):
    def default(self, o):
        return o.__dict__
