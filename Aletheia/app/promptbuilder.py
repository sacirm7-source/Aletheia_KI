class PromptBuilder:


    def __init__(self):

        print(
            "PromptBuilder geladen"
        )


    def bauen(
        self,
        frage,
        treffer
    ):

        kontext = ""


        for nummer, eintrag in enumerate(
            treffer[:2],
            start=1
        ):

            text = eintrag["text"][:200]

            kontext += (
                f"\nQuelle {nummer}: "
                f"{eintrag['quelle']}, "
                f"Seite {eintrag['seite']}\n"
                f"{text}\n"
            )


        prompt = f"""
Du bist ein wissenschaftlicher Assistent.

Nutze nur den folgenden Kontext.

Kontext:

{kontext}


Aufgabe:

{frage}


Antworte kurz und wissenschaftlich.
"""

        return prompt