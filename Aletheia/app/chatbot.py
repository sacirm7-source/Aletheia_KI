from ollama import chat


class ChatBot:

    def __init__(self):

        self.modell = "qwen2.5:3b"

        print(
            f"ChatBot geladen: {self.modell}"
        )


    def stream_antworten(self, prompt):

        stream = chat(

            model=self.modell,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            stream=True
        )


        for teil in stream:

            yield teil.message.content